#!/usr/bin/env python3
"""
Clock B — Per-Company Ongoing State-Diff Watchdog (Job 4)
Polls live homepages of tracked Tier-1 & Tier-2 startups, saves clean structural snapshots
(title, h1, meta description, careers/hiring links, security/subprocessor links, content hash)
in graph/snapshots/, diffs against prior snapshot, and writes staging/watchdog_deltas.json.
"""

import hashlib
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRAPH_NODES = ROOT / "graph" / "nodes.json"
SNAP_DIR = ROOT / "graph" / "snapshots"
OUT_PATH = ROOT / "staging" / "watchdog_deltas.json"

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) DealRadarWatchdog/2.0"

DEFAULT_WATCH_TARGETS = [
    {"id": "co-degla", "name": "Degla Inc", "url": "https://degla.ai"},
    {"id": "co-byteask", "name": "ByteAsk", "url": "https://byteask.ai/"},
    {"id": "co-stacktrace", "name": "Stacktrace", "url": "https://www.stacktrace.ai"},
    {"id": "co-surtrdefense", "name": "Surtr Defense Systems", "url": "https://surtrdefense.com"},
    {"id": "co-vernius", "name": "Vernius Systems", "url": "https://vernius.systems"},
    {"id": "co-constelli", "name": "Constelli", "url": "https://constelli.com"},
    {"id": "co-astrome", "name": "Astrome Technologies", "url": "https://astrome.co"},
    {"id": "co-atrisa", "name": "Atrisa", "url": "https://atrisa.ai"},
]


def extract_surface(html_text: str) -> dict:
    title_m = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.I | re.S)
    title = re.sub(r"\s+", " ", title_m.group(1)).strip() if title_m else ""

    meta_m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)["\']', html_text, re.I)
    meta_desc = meta_m.group(1).strip() if meta_m else ""

    h1s = [re.sub(r"<[^>]+>", "", m).strip() for m in re.findall(r"<h1[^>]*>(.*?)</h1>", html_text, re.I | re.S)]
    h1s = [re.sub(r"\s+", " ", h) for h in h1s if h][:3]

    lower = html_text.lower()
    has_careers = any(k in lower for k in ["/careers", "/jobs", "we're hiring", "we are hiring", "join our team", "greenhouse.io", "lever.co", "ashbyhq.com"])
    has_security_or_customers = any(k in lower for k in ["soc 2", "soc2", "subprocessors", "case studies", "customers", "ndaa", "idex"])

    normalized_text = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", html_text, flags=re.I | re.S)).strip()
    digest = hashlib.sha256(f"{title}|{meta_desc}|{'|'.join(h1s)}".encode("utf-8")).hexdigest()[:16]

    return {
        "title": title[:160],
        "meta_description": meta_desc[:260],
        "h1": h1s,
        "has_careers_signal": has_careers,
        "has_commercial_or_compliance_signal": has_security_or_customers,
        "surface_hash": digest,
        "text_length": len(normalized_text),
    }


def poll_target(target: dict) -> dict:
    url = target["url"]
    now = datetime.now(timezone.utc).isoformat()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=12) as resp:
            status = getattr(resp, "status", 200)
            body = resp.read(250_000).decode("utf-8", errors="replace")
        surface = extract_surface(body)
        return {"id": target["id"], "name": target["name"], "url": url, "checked_at": now, "http_status": status, "ok": True, "surface": surface}
    except Exception as e:
        return {"id": target["id"], "name": target["name"], "url": url, "checked_at": now, "http_status": None, "ok": False, "error": str(e)[:160]}


def main() -> None:
    SNAP_DIR.mkdir(parents=True, exist_ok=True)
    targets = list(DEFAULT_WATCH_TARGETS)
    seen_ids = {t["id"] for t in targets}

    # Add up to 10 more live websites from graph/nodes.json Tier-1/Watchlist companies
    if GRAPH_NODES.exists():
        try:
            nodes = json.loads(GRAPH_NODES.read_text())
            for n in nodes:
                if n.get("type") == "company" and n.get("website", "").startswith("http") and n["id"] not in seen_ids:
                    if "ycombinator.com" in n["website"] or "bookface" in n["website"]:
                        continue
                    targets.append({"id": n["id"], "name": n["name"], "url": n["website"]})
                    seen_ids.add(n["id"])
                    if len(targets) >= 16:
                        break
        except Exception:
            pass

    deltas = []
    for t in targets:
        snap_file = SNAP_DIR / f"{t['id']}.json"
        prev = json.loads(snap_file.read_text()) if snap_file.exists() else None
        curr = poll_target(t)

        event_type = "BASELINE_CAPTURED"
        note = "Initial live surface snapshot captured for ongoing diff tracking."

        if not curr["ok"]:
            event_type = "SITE_UNREACHABLE"
            note = f"Endpoint check returned error: {curr.get('error')}"
        elif prev and prev.get("ok"):
            ps = prev.get("surface", {})
            cs = curr.get("surface", {})
            changes = []
            if ps.get("surface_hash") != cs.get("surface_hash"):
                changes.append(f"Messaging/heading changed ('{ps.get('title')}' -> '{cs.get('title')}')")
            if not ps.get("has_careers_signal") and cs.get("has_careers_signal"):
                changes.append("Careers/hiring link newly appeared")
            if not ps.get("has_commercial_or_compliance_signal") and cs.get("has_commercial_or_compliance_signal"):
                changes.append("Commercial/compliance badge (SOC2/NDAA/customers) newly appeared")
            if changes:
                event_type = "SURFACE_DELTA_DETECTED"
                note = "; ".join(changes)
            else:
                event_type = "NO_CHANGE"
                note = "Homepage messaging and hiring surface unchanged since last snapshot."

        if curr["ok"]:
            snap_file.write_text(json.dumps(curr, indent=2))

        deltas.append({
            "company_id": t["id"],
            "company": t["name"],
            "url": t["url"],
            "checked_at": curr["checked_at"],
            "event_type": event_type,
            "note": note,
            "http_status": curr.get("http_status"),
            "surface": curr.get("surface", {}),
        })

    out = {
        "desk": "clock_b_entity_watchdog",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "polled_count": len(deltas),
        "live_ok_count": sum(1 for d in deltas if d.get("http_status") == 200),
        "deltas": deltas,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(out, indent=2))
    print(f"[Clock B — Entity Watchdog] Polled {len(deltas)} tracked startup websites ({out['live_ok_count']} live HTTP 200 snapshots stored).")


if __name__ == "__main__":
    main()
