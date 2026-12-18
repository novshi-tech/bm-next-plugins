#!/usr/bin/env python3
"""Lists the files under a folder and pulls a little text from each, for writing descriptions.

    scan_files.py FOLDER --out WORKDIR [--batch-size 30] [--head-chars 1200]

Writes WORKDIR/inventory.jsonl (one line per file) and WORKDIR/batches/batch-NNN.json
(the files that need a description, a few dozen per batch, with only what a reader needs).

Each inventory line has: id (stable, from the relative path), path (relative, "/" separated),
folders, name, ext, kind (pdf, spreadsheet, document, slides, text, image, other), size, sha256,
date (from the photo's EXIF, else a date in the file name, else the modified time),
date_source, head (the first characters of the text, when there is text), and problems
(too_large, unsupported_type, empty, no_text).

Only the standard library is required. pypdf (or the pdftotext command) is used for PDFs and
Pillow for photo dates when they are installed; without them those fields stay empty.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
from xml.etree import ElementTree

MAX_BYTES = 10 * 1024 * 1024  # uploadWorkFile's limit
SKIPPED_NAMES = {"thumbs.db", "desktop.ini", ".ds_store"}
UNSUPPORTED = {".html", ".htm", ".svg", ".xml", ".js", ".mjs", ".vbs", ".bat", ".cmd", ".ps1", ".sh", ".exe", ".dll", ".lnk", ".url"}
KINDS = {
    "pdf": {".pdf"},
    "spreadsheet": {".xlsx", ".xlsm", ".xls", ".csv"},
    "document": {".docx", ".doc", ".rtf"},
    "slides": {".pptx", ".ppt"},
    "text": {".txt", ".md"},
    "image": {".jpg", ".jpeg", ".png", ".heic", ".heif", ".gif", ".webp", ".bmp", ".tif", ".tiff"},
}
DATE_IN_NAME = re.compile(r"(20\d{2})[-_.年]?(0[1-9]|1[0-2])[-_.月]?(0[1-9]|[12]\d|3[01])?")


def kind_of(ext):
    for kind, exts in KINDS.items():
        if ext in exts:
            return kind
    return "other"


def file_id(rel):
    return hashlib.sha1(rel.encode("utf-8")).hexdigest()[:12]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def squeeze(text, limit):
    text = re.sub(r"[ \t\u3000]+", " ", text)
    text = re.sub(r"\s*\n\s*", "\n", text).strip()
    return text[:limit]


def xml_texts(data, tag):
    """Returns the text of every element whose local name is tag, in order."""
    root = ElementTree.fromstring(data)
    return [el.text or "" for el in root.iter() if el.tag.rsplit("}", 1)[-1] == tag]


def xlsx_head(path, limit):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        shared = xml_texts(z.read("xl/sharedStrings.xml"), "t") if "xl/sharedStrings.xml" in names else []
        sheet_names = []
        if "xl/workbook.xml" in names:
            root = ElementTree.fromstring(z.read("xl/workbook.xml"))
            sheet_names = [el.get("name", "") for el in root.iter() if el.tag.rsplit("}", 1)[-1] == "sheet"]
        sheets = sorted(
            (n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)),
            key=lambda n: int(re.search(r"(\d+)", n.rsplit("/", 1)[-1]).group(1)),
        )
        out = []
        if sheet_names:
            out.append("シート: " + ", ".join(sheet_names))
        for sheet in sheets[:2]:
            root = ElementTree.fromstring(z.read(sheet))
            for row in (el for el in root.iter() if el.tag.rsplit("}", 1)[-1] == "row"):
                cells = []
                for c in (el for el in row if el.tag.rsplit("}", 1)[-1] == "c"):
                    t = c.get("t")
                    value = None
                    for child in c.iter():
                        local = child.tag.rsplit("}", 1)[-1]
                        if local == "v":
                            value = child.text
                        elif local == "t" and t == "inlineStr":
                            value = child.text
                    if value is None:
                        continue
                    if t == "s":
                        try:
                            value = shared[int(value)]
                        except (ValueError, IndexError):
                            continue
                    cells.append(value.strip())
                cells = [v for v in cells if v]
                if cells:
                    out.append(" | ".join(cells))
                if sum(len(x) for x in out) > limit:
                    return "\n".join(out)
        return "\n".join(out)


def docx_head(path, limit):
    with zipfile.ZipFile(path) as z:
        root = ElementTree.fromstring(z.read("word/document.xml"))
    paragraphs = []
    for p in (el for el in root.iter() if el.tag.rsplit("}", 1)[-1] == "p"):
        text = "".join(el.text or "" for el in p.iter() if el.tag.rsplit("}", 1)[-1] == "t")
        if text.strip():
            paragraphs.append(text)
        if sum(len(x) for x in paragraphs) > limit:
            break
    return "\n".join(paragraphs)


def pptx_head(path, limit):
    with zipfile.ZipFile(path) as z:
        slides = sorted(
            (n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
            key=lambda n: int(re.search(r"(\d+)", n.rsplit("/", 1)[-1]).group(1)),
        )
        out = []
        for s in slides[:3]:
            out.append(" ".join(t for t in xml_texts(z.read(s), "t") if t.strip()))
            if sum(len(x) for x in out) > limit:
                break
    return "\n".join(out)


def pdf_head(path, limit):
    try:
        import pypdf  # noqa: PLC0415
        reader = pypdf.PdfReader(path)
        text = ""
        for page in reader.pages[:2]:
            text += (page.extract_text() or "") + "\n"
            if len(text) > limit:
                break
        return text
    except ImportError:
        pass
    if shutil.which("pdftotext"):
        result = subprocess.run(["pdftotext", "-l", "2", "-enc", "UTF-8", path, "-"], capture_output=True, timeout=60)
        return result.stdout.decode("utf-8", "replace")
    return ""


def text_head(path, limit):
    with open(path, "rb") as f:
        data = f.read(limit * 4)
    for encoding in ("utf-8-sig", "cp932"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", "replace")


def head_of(path, ext, limit):
    try:
        if ext in (".xlsx", ".xlsm"):
            return xlsx_head(path, limit)
        if ext == ".docx":
            return docx_head(path, limit)
        if ext == ".pptx":
            return pptx_head(path, limit)
        if ext == ".pdf":
            return pdf_head(path, limit)
        if ext in (".csv", ".txt", ".md"):
            return text_head(path, limit)
    except Exception as e:  # a broken file should not stop the scan
        print(f"warning: could not read {path}: {e}", file=sys.stderr)
    return ""


def exif_date(path):
    try:
        from PIL import Image  # noqa: PLC0415
    except ImportError:
        return None
    try:
        with Image.open(path) as img:
            exif = img.getexif()
            value = exif.get_ifd(0x8769).get(0x9003) or exif.get(0x0132)  # DateTimeOriginal, DateTime
    except Exception:
        return None
    if value:
        m = re.match(r"(\d{4}):(\d{2}):(\d{2})", str(value))
        if m:
            return "-".join(m.groups())
    return None


def name_date(name):
    m = DATE_IN_NAME.search(unicodedata.normalize("NFKC", name))
    if not m:
        return None
    year, month, day = m.groups()
    return f"{year}-{month}-{day}" if day else f"{year}-{month}"


def date_of(path, rel, kind, mtime):
    if kind == "image":
        d = exif_date(path)
        if d:
            return d, "exif"
    d = name_date(rel)
    if d:
        return d, "name"
    return datetime.date.fromtimestamp(mtime).isoformat(), "modified"


def scan(root, head_chars):
    entries = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for name in sorted(filenames):
            if name.lower() in SKIPPED_NAMES or name.startswith("~$") or name.startswith("."):
                continue
            path = os.path.join(dirpath, name)
            if not os.path.isfile(path):
                continue
            rel = os.path.relpath(path, root).replace(os.sep, "/")
            ext = os.path.splitext(name)[1].lower()
            kind = kind_of(ext)
            stat = os.stat(path)
            problems = []
            if stat.st_size > MAX_BYTES:
                problems.append("too_large")
            if ext in UNSUPPORTED:
                problems.append("unsupported_type")
            if stat.st_size == 0:
                problems.append("empty")
            head = ""
            if not problems and kind not in ("image", "other"):
                head = squeeze(head_of(path, ext, head_chars), head_chars)
                if not head:
                    problems.append("no_text")
            date, date_source = date_of(path, rel, kind, stat.st_mtime)
            entries.append({
                "id": file_id(rel),
                "path": rel,
                "folders": rel.split("/")[:-1],
                "name": name,
                "ext": ext,
                "kind": kind,
                "size": stat.st_size,
                "sha256": sha256(path),
                "date": date,
                "date_source": date_source,
                "head": head,
                "problems": problems,
            })
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder")
    parser.add_argument("--out", required=True, help="work folder for inventory.jsonl and batches/")
    parser.add_argument("--batch-size", type=int, default=30)
    parser.add_argument("--head-chars", type=int, default=1200)
    args = parser.parse_args()

    entries = scan(args.folder, args.head_chars)
    os.makedirs(os.path.join(args.out, "batches"), exist_ok=True)
    with open(os.path.join(args.out, "inventory.jsonl"), "w", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")

    # Photos and files that cannot be uploaded are not sent to the reader.
    to_describe = [e for e in entries if e["kind"] != "image" and not ({"too_large", "unsupported_type", "empty"} & set(e["problems"]))]
    batches = [to_describe[i:i + args.batch_size] for i in range(0, len(to_describe), args.batch_size)]
    for n, batch in enumerate(batches, 1):
        items = [{k: e[k] for k in ("id", "path", "kind", "date", "head")} for e in batch]
        with open(os.path.join(args.out, "batches", f"batch-{n:03d}.json"), "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=1)

    counts = {}
    for e in entries:
        counts[e["kind"]] = counts.get(e["kind"], 0) + 1
    problems = {}
    for e in entries:
        for p in e["problems"]:
            problems[p] = problems.get(p, 0) + 1
    duplicates = len(entries) - len({e["sha256"] for e in entries})
    print(json.dumps({
        "files": len(entries),
        "bytes": sum(e["size"] for e in entries),
        "kinds": counts,
        "problems": problems,
        "same_content": duplicates,
        "batches": len(batches),
        "to_describe": len(to_describe),
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
