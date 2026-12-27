#!/usr/bin/env python3
"""
Clock A — Optional BYO YC Bookface Collector (W26–F26, Balanced 50/50)
Requires the user to install and authenticate their OWN `yc` CLI login (`yc auth login`)
or point YC_CLI_BIN to their local `yc` binary. Output stays in gitignored staging/desk_a_yc.json.
If `yc` is not installed or authenticated, this collector skips cleanly so the rest of the harness runs normally.
"""

import csv
import io
import json
import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "config" / "sources.json"
OUT_PATH = ROOT / "staging" / "desk_a_yc.json"

YC_BIN = os.environ.get("YC_CLI_BIN") or shutil.which("yc") or ""


def run_yc_search(query: str, batches: list[str]) -> list[dict]:
    if not YC_BIN or not os.path.exists(YC_BIN):
        return []
    payload = {
        "query": query,
        "filters": {"batch": batches, "status": ["Active"]},
        "extra_fields": "website,long_description,industry,subindustry,tags,regions,current_location,active_founders.bio,active_founders.title,latest_round_raised,team_size",
        "limit": 20,
    }
    cmd = [YC_BIN, "tools", "run", "search.companies", "--input", json.dumps(payload), "--json"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if proc.returncode != 0:
            return []
        stdout = proc.stdout.strip()
        idx = stdout.find("{")
        if idx == -1:
            return []
        data = json.loads(stdout[idx:])
        csv_text = data.get("result", {}).get("csv_results", "")
        if not csv_text:
            return []
        return list(csv.DictReader(io.StringIO(csv_text)))
    except Exception:
        return []


def parse_markdown_links(raw: str) -> list[dict]:
    results = []
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^\)]+)\)", raw or ""):
        results.append({"name": m.group(1).strip(), "url": m.group(2).strip()})
    return results


def parse_company_link(raw: str) -> tuple[str, str]:
    m = re.search(r"\[([^\]]+)\]\((https?://[^\)]+)\)", raw or "")
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return (raw or "").strip(), ""


def main() -> None:
    sources = json.loads(SOURCES_PATH.read_text())
    cfg = sources["clock_a_ecosystem_radar"]["yc_bookface"]
    batches = cfg["batches"]
    queries = cfg["queries"]

    by_id: dict[str, dict] = {}
    errors: list[str] = []

    if not YC_BIN or not os.path.exists(YC_BIN):
        msg = "Optional BYO YC Bookface CLI not found in PATH (set YC_CLI_BIN or run `yc auth login` if you have Bookface access). Skipping Desk A Bookface pull."
        errors.append(msg)
        print(f"[Clock A — YC Bookface] {msg}")
    else:
        for q in queries:
            for r in run_yc_search(q, batches):
                cid = (r.get("id") or "").strip()
                if not cid:
                    continue
                name, bf_url = parse_company_link(r.get("link") or r.get("name") or "")
                name = name or (r.get("name") or "").strip()
                if not name:
                    continue
                if cid in by_id:
                    if q not in by_id[cid]["matched_queries"]:
                        by_id[cid]["matched_queries"].append(q)
                    continue
                by_id[cid] = {
                    "yc_id": cid,
                    "name": name,
                    "batch": (r.get("batch") or "").strip(),
                    "status": (r.get("status") or "").strip(),
                    "one_liner": (r.get("one_liner") or "").strip(),
                    "long_description": " ".join((r.get("long_description") or "").split()),
                    "website": (r.get("website") or "").strip(),
                    "bookface_url": bf_url,
                    "partners": (r.get("partners") or "").strip(),
                    "industry": (r.get("industry") or "").strip(),
                    "subindustry": (r.get("subindustry") or "").strip(),
                    "tags": (r.get("tags") or "").strip(),
                    "regions": (r.get("regions") or "").strip(),
                    "location": (r.get("current_location") or "").strip(),
                    "latest_round_raised": (r.get("latest_round_raised") or "").strip(),
                    "team_size": (r.get("team_size") or "").strip(),
                    "founders": parse_markdown_links(r.get("active_founders.link") or ""),
                    "founder_bios": (r.get("active_founders.bio") or "").strip(),
                    "matched_queries": [q],
                }
        print(f"[Clock A — YC Bookface] Collected {len(by_id)} unique active startups across {len(queries)} balanced queries.")

    out = {
        "desk": "clock_a_yc_bookface",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "batches": batches,
        "query_count": len(queries),
        "count": len(by_id),
        "errors": errors,
        "companies": list(by_id.values()),
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
