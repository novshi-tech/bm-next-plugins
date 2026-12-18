#!/usr/bin/env python3
"""Uploads the rows of a checked plan to ビルメンNEXT as work files (uploadWorkFile).

    export GW_TOKEN=... GW_BASE_URL=...     # from the issue_token tool
    upload_plan.py FOLDER WORKDIR/plan.csv [--dry-run] [--limit 100]

FOLDER is the folder that was scanned (the plan's paths are relative to it). Only rows whose
action is "upload" go up; the script stops before uploading anything while any row is still
"review". Each row is related to its partner (PARTNER), and also to work_id (WORK) and
work_id + execution_schedule_id (EXECUTION) when those are filled in.

Every result is appended to WORKDIR/uploaded.jsonl as soon as it comes back, and rows already
there are passed over, so running the same command again carries on where it stopped (for
example after the gateway token expired). Before each upload it looks for a file with the
same name and size already in ビルメンNEXT and records it as "exists" instead.
"""
import argparse
import base64
import csv
import json
import os
import sys
import time

# bm_next_graphql.py and gwlib.py are copies of the bm-next skill's, since Cowork installs
# each skill on its own ("bm-next:file-import") and the sibling skill is not at a known path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bm_next_graphql  # noqa: E402
import gwlib  # noqa: E402

UPLOAD = """mutation($i: UploadWorkFileInput!) {
  uploadWorkFile(input: $i) { result file { id fileName size } }
}"""
FIND = """query($text: String!) { workFiles(text: $text, first: 50) { id fileName size } }"""


def relations_of(row):
    relations = []
    if row.get("partner_id"):
        relations.append({"targetType": "PARTNER", "partnerId": row["partner_id"]})
    if row.get("work_id"):
        relations.append({"targetType": "WORK", "workId": row["work_id"]})
        if row.get("execution_schedule_id"):
            relations.append({
                "targetType": "EXECUTION",
                "workId": row["work_id"],
                "executionScheduleId": row["execution_schedule_id"],
            })
    return relations


def load_done(log_path):
    done = set()
    if os.path.exists(log_path):
        with open(log_path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    item = json.loads(line)
                    if item.get("result") in ("SUCCESS", "exists"):
                        done.add(item["id"])
    return done


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder")
    parser.add_argument("plan")
    parser.add_argument("--dry-run", action="store_true", help="show what would be uploaded, upload nothing")
    parser.add_argument("--limit", type=int, help="upload at most this many files in this run")
    args = parser.parse_args()

    with open(args.plan, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    pending = [r for r in rows if r.get("action") == "review"]
    if pending:
        raise SystemExit(f"{len(pending)} rows are still 'review' (e.g. {pending[0]['path']}); set each to upload or skip first")
    for r in rows:
        if r.get("action") == "upload" and not relations_of(r):
            raise SystemExit(f"{r['path']}: action is upload but there is nothing to relate it to")

    log_path = os.path.join(os.path.dirname(os.path.abspath(args.plan)), "uploaded.jsonl")
    done = load_done(log_path)
    todo = [r for r in rows if r.get("action") == "upload" and r["id"] not in done]
    if args.limit:
        todo = todo[:args.limit]
    print(f"{len(todo)} to upload ({len(done)} already done)", file=sys.stderr)
    if args.dry_run:
        for r in todo:
            print(f"{r['path']}\t{r['partner_name']}\t{r['description']}")
        return

    base, token = gwlib.gateway_env()
    counts = {}
    with open(log_path, "a", encoding="utf-8") as log:
        for n, r in enumerate(todo, 1):
            path = os.path.join(args.folder, *r["path"].split("/"))
            name = os.path.basename(path)
            entry = {"id": r["id"], "path": r["path"], "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
            try:
                existing, errors = bm_next_graphql.run(base, token, FIND, {"text": name})
                bm_next_graphql.fail_on_errors(errors)
                same = [f for f in (existing or {}).get("workFiles", []) if f["fileName"] == name and str(f["size"]) == str(r["size"])]
                if same:
                    entry.update(result="exists", fileId=same[0]["id"])
                else:
                    with open(path, "rb") as f:
                        content = base64.b64encode(f.read()).decode()
                    variables = {"i": {
                        "fileBase64": content,
                        "fileName": name,
                        "description": r["description"],
                        "relations": relations_of(r),
                    }}
                    data, errors = bm_next_graphql.run(base, token, UPLOAD, variables)
                    bm_next_graphql.fail_on_errors(errors)
                    payload = data["uploadWorkFile"]
                    entry["result"] = payload["result"]
                    if payload.get("file"):
                        entry["fileId"] = payload["file"]["id"]
            except SystemExit as e:
                # An HTTP error (often an expired token): keep what is done and stop.
                print(f"stopped at {r['path']}: {e}", file=sys.stderr)
                print("issue a new token and run the same command again to carry on", file=sys.stderr)
                break
            log.write(json.dumps(entry, ensure_ascii=False) + "\n")
            log.flush()
            counts[entry["result"]] = counts.get(entry["result"], 0) + 1
            if n % 20 == 0:
                print(f"{n}/{len(todo)}", file=sys.stderr)
    print(json.dumps(counts, ensure_ascii=False))
    failed = {k: v for k, v in counts.items() if k not in ("SUCCESS", "exists")}
    if failed:
        raise SystemExit(f"some uploads failed: {failed} (see {log_path})")


if __name__ == "__main__":
    main()
