#!/usr/bin/env python3
"""Joins the scan, the descriptions and the partners into one table to check before uploading.

    build_plan.py WORKDIR --partners partners.json [--folder-partner map.csv]

Reads WORKDIR/inventory.jsonl (scan_files.py), WORKDIR/described/*.jsonl (one JSON object per
line: id, description, partner, doc_type, year_month) and partners.json (a JSON array of
{id, name}, e.g. from bm_next_all.py). --folder-partner is an optional CSV of folder,partner_name
for folders whose name does not match a partner.

Writes WORKDIR/plan.csv (UTF-8 with BOM, so Excel opens it) and prints a summary. In the plan,
action is one of:
  upload  partner found, ready to go
  review  no partner, or no description: fix the row, then set action to upload or skip
  skip    cannot or need not be uploaded (too large, unsupported, empty, same content as another row)
"""
import argparse
import csv
import glob
import json
import os
import re
import sys
import unicodedata

COLUMNS = [
    "id", "path", "kind", "size", "date", "description", "doc_type", "partner_guess",
    "partner_id", "partner_name", "match", "work_id", "execution_schedule_id", "action", "note",
]
COMPANY_WORDS = re.compile(r"株式会社|有限会社|合同会社|一般社団法人|一般財団法人|\(株\)|\(有\)|\(同\)|㈱|㈲|様|御中|殿")
DESCRIPTION_MAX = 500


def normalize(name):
    text = unicodedata.normalize("NFKC", name or "")
    text = COMPANY_WORDS.sub("", text)
    return re.sub(r"[\s・\-_.,、。()（）「」]", "", text).lower()


class PartnerIndex:
    def __init__(self, partners):
        self.partners = [p for p in partners if p.get("id") and p.get("name")]
        self.by_key = {}
        for p in self.partners:
            self.by_key.setdefault(normalize(p["name"]), []).append(p)

    def find(self, name):
        """Returns (partner or None, "exact" | "partial" | "ambiguous" | "")."""
        key = normalize(name)
        if len(key) < 2:
            return None, ""
        exact = self.by_key.get(key, [])
        if len(exact) == 1:
            return exact[0], "exact"
        if len(exact) > 1:
            return None, "ambiguous"
        partial = [p for k, ps in self.by_key.items() if len(k) >= 2 and (k in key or key in k) for p in ps]
        if len(partial) == 1:
            return partial[0], "partial"
        if len(partial) > 1:
            return None, "ambiguous"
        return None, ""


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_descriptions(workdir):
    described = {}
    for path in sorted(glob.glob(os.path.join(workdir, "described", "*.jsonl"))):
        for item in load_jsonl(path):
            if item.get("id"):
                described[item["id"]] = item
    return described


def load_folder_map(path):
    if not path:
        return {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        return {row["folder"]: row["partner_name"] for row in csv.DictReader(f) if row.get("folder")}


def photo_description(entry, partner_name):
    folder = "/".join(entry["folders"])
    parts = [partner_name or "", folder, entry["date"], "写真"]
    return " ".join(p for p in parts if p)


def plan_rows(inventory, described, index, folder_map):
    rows = []
    seen = {}
    for e in inventory:
        d = described.get(e["id"], {})
        row = {c: "" for c in COLUMNS}
        row.update({k: e[k] for k in ("id", "path", "kind", "size", "date")})
        row["description"] = (d.get("description") or "").strip()[:DESCRIPTION_MAX]
        row["doc_type"] = d.get("doc_type") or ""
        row["partner_guess"] = d.get("partner") or ""
        if d.get("year_month"):
            row["date"] = d["year_month"] if e["date_source"] == "modified" else e["date"]

        # The reader's guess first, then the folders from the deepest up, then the map.
        partner, match = None, ""
        candidates = [row["partner_guess"]] + list(reversed(e["folders"]))
        for i in range(len(e["folders"]), 0, -1):
            mapped = folder_map.get("/".join(e["folders"][:i])) or folder_map.get(e["folders"][i - 1])
            if mapped:
                candidates.insert(0, mapped)
                break
        for name in candidates:
            if not name:
                continue
            partner, match = index.find(name)
            if partner or match == "ambiguous":
                break
        if partner:
            row["partner_id"], row["partner_name"], row["match"] = partner["id"], partner["name"], match
        else:
            row["match"] = match or "none"

        if e["kind"] == "image" and not row["description"]:
            row["description"] = photo_description(e, row["partner_name"])

        notes = list(e["problems"])
        blocking = {"too_large", "unsupported_type", "empty"} & set(e["problems"])
        if e["sha256"] in seen:
            row["action"] = "skip"
            notes.append(f"same content as {seen[e['sha256']]}")
        elif blocking:
            row["action"] = "skip"
        elif not row["partner_id"] or not row["description"]:
            row["action"] = "review"
            if not row["description"]:
                notes.append("no description")
        else:
            row["action"] = "upload"
        seen.setdefault(e["sha256"], e["path"])
        row["note"] = "; ".join(notes)
        rows.append(row)
    return rows


def summarize(rows):
    by_action, by_partner = {}, {}
    for r in rows:
        by_action[r["action"]] = by_action.get(r["action"], 0) + 1
        if r["action"] == "upload":
            name = r["partner_name"]
            by_partner[name] = by_partner.get(name, 0) + 1
    unmatched = {}
    for r in rows:
        if r["action"] == "review" and not r["partner_id"]:
            top = r["path"].split("/")[0] if "/" in r["path"] else "(top)"
            unmatched[top] = unmatched.get(top, 0) + 1
    return {
        "rows": len(rows),
        "actions": by_action,
        "upload_by_partner": dict(sorted(by_partner.items(), key=lambda kv: -kv[1])),
        "no_partner_by_top_folder": dict(sorted(unmatched.items(), key=lambda kv: -kv[1])),
        "partial_matches": sum(1 for r in rows if r["match"] == "partial"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workdir")
    parser.add_argument("--partners", required=True, help="JSON array of {id, name}")
    parser.add_argument("--folder-partner", help="CSV with columns folder,partner_name")
    args = parser.parse_args()

    inventory = load_jsonl(os.path.join(args.workdir, "inventory.jsonl"))
    with open(args.partners, encoding="utf-8") as f:
        partners = json.load(f)
    if isinstance(partners, dict):  # the raw response of a single page
        partners = next(iter(partners.values())).get("results", [])
    rows = plan_rows(inventory, load_descriptions(args.workdir), PartnerIndex(partners), load_folder_map(args.folder_partner))

    out = os.path.join(args.workdir, "plan.csv")
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {out}", file=sys.stderr)
    print(json.dumps(summarize(rows), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
