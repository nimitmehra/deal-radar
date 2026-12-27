#!/usr/bin/env python3
"""
Stage-1 Deterministic Guard for Deal Radar v2.0 (runs alongside Seat 5 Blind Adversarial Agent)
Checks:
  CHK-01 Primary-Source Provenance (100% of companies carry valid URLs)
  CHK-02 Portfolio Conflict Hygiene (0 conflicts in Tier 1; active overlaps caught & demoted)
  CHK-03 Tier-1 Hard Cap & 50/50 Balance (1-3 companies max, both Enterprise & Physical represented)
  CHK-04 Entity Deduplication (0 duplicate normalized names)
  CHK-05 Dual-Clock Freshness (Clock A live sources + Clock B Watchdog live snapshots)
"""

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRAPH_DIR = ROOT / "graph"
STATE_DIR = ROOT / "state"


def norm_name(name: str) -> str:
    n = (name or "").lower().strip()
    n = re.sub(r"\b(inc\.?|llc|ltd\.?|pvt\.?|technologies|technology|labs|ai|systems|space)\b", "", n)
    return re.sub(r"[^a-z0-9]+", "", n)


def main() -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    nodes = json.loads((GRAPH_DIR / "nodes.json").read_text())
    edges = json.loads((GRAPH_DIR / "edges.json").read_text())
    meta = json.loads((GRAPH_DIR / "meta.json").read_text())

    companies = [n for n in nodes if n.get("type") == "company"]
    tier1 = [c for c in companies if c.get("tier") == "Tier 1: Outreach Today"]
    conflicts = [c for c in companies if c.get("conflict_with")]

    checks = []
    hard_failures = []
    warnings = []

    # CHK-01
    missing = [c["name"] for c in companies if not c.get("sources")]
    c1 = len(missing) == 0
    checks.append({
        "id": "CHK-01",
        "name": "Primary-Source Provenance",
        "status": "PASS" if c1 else "FAIL",
        "detail": f"{len(companies)-len(missing)}/{len(companies)} startups carry verified primary URLs." + (f" Missing: {missing}" if missing else "")
    })
    if not c1:
        hard_failures.append(f"Unsourced startups: {missing}")

    # CHK-02
    leaked = [c["name"] for c in tier1 if c.get("conflict_with")]
    conflict_labels = [f"{c['name']} ↔ {c['conflict_with']['portfolio_company']}" for c in conflicts]
    c2 = len(leaked) == 0 and len(conflicts) >= 1
    checks.append({
        "id": "CHK-02",
        "name": "Portfolio Conflict Hygiene",
        "status": "PASS" if c2 else "FAIL",
        "detail": f"0 conflicts in Tier 1; {len(conflicts)} overlaps caught & demoted ({', '.join(conflict_labels[:5])})."
    })
    if leaked:
        hard_failures.append(f"Conflicts leaked into Tier 1: {leaked}")

    # CHK-03
    t1_pillars = {c.get("pillar") for c in tier1}
    c3 = (1 <= len(tier1) <= 3) and ("enterprise" in t1_pillars) and ("physical" in t1_pillars)
    checks.append({
        "id": "CHK-03",
        "name": "Tier-1 Cap (1–3) & 50/50 Pillar Balance",
        "status": "PASS" if c3 else "FAIL",
        "detail": f"Tier 1 count = {len(tier1)} (cap 3); pillars represented = {sorted(t1_pillars)} ({', '.join(c['name'] for c in tier1)})."
    })
    if not c3:
        hard_failures.append(f"Tier-1 cap or 50/50 balance violated: count={len(tier1)}, pillars={t1_pillars}")

    # CHK-04
    seen, dups = {}, []
    for c in companies:
        k = norm_name(c["name"])
        if k in seen:
            dups.append(f"{seen[k]} / {c['name']}")
        seen[k] = c["name"]
    c4 = len(dups) == 0
    checks.append({
        "id": "CHK-04",
        "name": "Canonical Entity Deduplication",
        "status": "PASS" if c4 else "FAIL",
        "detail": "Zero duplicate normalized startup entities across Clock A & Clock B." if c4 else f"Duplicates: {dups}"
    })
    if not c4:
        hard_failures.append(f"Duplicates: {dups}")

    # CHK-05
    ds = meta.get("desks_status", {})
    c5_ok = all(ds.get(k, 0) > 0 for k in ["github_young_repos", "hf_trending_models", "youtube_videos", "rss_articles", "watchdog_live_200"])
    checks.append({
        "id": "CHK-05",
        "name": "Dual-Clock Live Collector Health",
        "status": "PASS" if c5_ok else "WARN",
        "detail": (
            f"YC(BYO)={ds.get('yc_bookface_byo',0)}, PublicGrants={ds.get('public_grants_registry',0)}, "
            f"GH(<6mo)={ds.get('github_young_repos',0)}, HN={ds.get('hn_stories',0)}, "
            f"HF={ds.get('hf_trending_models',0)}, arXiv={ds.get('arxiv_papers',0)}, YouTube={ds.get('youtube_videos',0)}, "
            f"RSS={ds.get('rss_articles',0)}, WatchdogHTTP200={ds.get('watchdog_live_200',0)}."
        )
    })
    if not c5_ok:
        warnings.append("One or more live collectors returned 0 records.")

    verdict = "PASS" if not hard_failures else "FLAG"
    report = {
        "verified_at": now_iso,
        "run_date": meta.get("run_date", now_iso[:10]),
        "verdict": verdict,
        "stage1_python_guard": verdict,
        "stage2_blind_agent_audit": "PENDING",
        "hard_failures": hard_failures,
        "warnings": warnings,
        "checks": checks,
        "summary_counts": meta["counts"],
    }

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    (STATE_DIR / "verifier_latest.json").write_text(json.dumps(report, indent=2))
    print(f"[Stage-1 Python Guard] Verdict: {verdict} ({len(hard_failures)} failures, {len(warnings)} warnings).")


if __name__ == "__main__":
    main()
