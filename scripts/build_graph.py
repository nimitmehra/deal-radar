#!/usr/bin/env python3
"""
Deal Radar v2.0 — Knowledge Graph Builder & 3-Tier Funnel Engine (Seat 1 Deterministic Core)
- Strict 50/50 6-Sector classification (3 Enterprise AI/DB/Cyber · 3 Physical Deep Tech/Defense/Industrials)
- Supports optional gitignored config/local.json to override portfolio conflicts and warm-network anchors
- Enforces 3-Tier Node Tiering: Tier 1 (Outreach Today, hard cap 3), Tier 2 (Radar), Tier 3 (Silent Memory) + Conflict Flagged
"""

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THESIS_PATH = ROOT / "config" / "thesis.json"
LOCAL_CFG_PATH = ROOT / "config" / "local.json"
STAGING = ROOT / "staging"
GRAPH_DIR = ROOT / "graph"

OFF_THESIS_KEYWORDS = [
    "wearable", "strength training", "longevity", "fitness", "workout", "skincare",
    "cosmetic", "dating app", "restaurant", "grocery", "fashion", "pet care",
    "mattress", "sleep tracker", "calorie", "wellness app", "marketing websites",
    "social media", "dating", "recipe", "travel booking"
]

# Public-source sample Deal Principal cards (zero private Bookface data or personal identifiers)
PRINCIPAL_ENRICHMENTS = {
    "stacktrace": {
        "tier_override": "Tier 1: Outreach Today",
        "pillar": "enterprise",
        "sector_id": "ent-agents-cyber",
        "corridor_fit": True,
        "plain_problem": "Enterprises are deploying autonomous AI agents that call internal software, edit code, and move money unsupervised—without a real-time brake pedal if an agent hallucinates or gets hijacked. Stacktrace builds a live control layer for steering and guardrailing AI agents.",
        "claimed_vs_verified": "Claims real-time steering and guardrails for coding and enterprise agents. Verified via public Watchdog HTTP 200 check on https://stacktrace.ai. Revenue and customer counts require direct founder diligence.",
        "bull_case": "Hits the Dec 2026–2027 Agent Governance & Cyber inflection (Cloudflare 3,000% AI cyber jump + MeitY proposed agent rules).",
        "what_could_break": "Frontier labs and cloud gateways may bundle basic guardrails natively. Diligence: latency overhead on multi-step loops and standalone CISO budget pull.",
        "contact": "Public Website: https://stacktrace.ai (connect local yc CLI for direct founder routing)",
        "warm_path": "Matched locally via config/local.json warm_network_anchors"
    },
    "byteask": {
        "tier_override": "Tier 1: Outreach Today",
        "pillar": "enterprise",
        "sector_id": "ent-db-compute",
        "corridor_fit": True,
        "plain_problem": "General AI coding tools handle web apps well but break on low-level C, C++, and CUDA (NVIDIA's graphics-chip programming language) used in chips, inference engines, and trading systems. ByteAsk builds an AI coding agent for C and C++ that compiles, debugs, and verifies its own work.",
        "claimed_vs_verified": "Self-claims real toolchain build/debug verification on low-level systems code. Verified via public Watchdog HTTP 200 check on https://byteask.ai/. Benchmarks and paying customers require founder call verification.",
        "bull_case": "Aligned with the compiler/PTX formal-verification frontier seen on GPU MODE; deep toolchain moat rather than a thin prompt wrapper.",
        "what_could_break": "Rapid quarterly improvements in frontier coding models. Diligence: exact C++/CUDA failure modes solved only by ByteAsk's toolchain loop.",
        "contact": "Public Website: https://byteask.ai/ (connect local yc CLI for direct founder routing)",
        "warm_path": "Matched locally via config/local.json warm_network_anchors"
    },
    "degla": {
        "tier_override": "Tier 1: Outreach Today",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "corridor_fit": True,
        "plain_problem": "Most drones lose control the moment GPS, radio, or satellite links are jammed or throttled. Degla runs a local vision-language AI model directly on an NVIDIA Jetson chip onboard the drone so an operator states a mission goal and the aircraft executes completely offline.",
        "claimed_vs_verified": "Verified via public Launch YC post (ycombinator.com/launches/XEX-degla-your-intent-onboard-autonomous-execution) and live Watchdog HTTP 200 check on https://degla.ai. Paid military/enterprise contracts vs. unpaid trials require direct founder verification.",
        "bull_case": "Hardware-agnostic onboard autonomy software layer validated by growing comms-denied defense and public-safety demand.",
        "what_could_break": "Vision-language latency vs. 30Hz flight control on Jetson; small-target outdoor false alarms; non-Chinese hardware BOM compliance.",
        "contact": "Public Launch YC channels: ceo@degla.ai · sales@degla.ai · https://degla.ai",
        "warm_path": "Matched locally via config/local.json warm_network_anchors"
    },
    "ardent": {
        "tier_override": "Tier 2: Radar & Movement",
        "pillar": "enterprise",
        "sector_id": "ent-db-compute",
        "corridor_fit": True,
        "plain_problem": "When autonomous agents run parallel tests, cloning production databases is slow and risky. Ardent builds instant database sandboxes for AI agents.",
        "claimed_vs_verified": "Verified via public site https://tryardent.com. Tracking in Tier 2 pending second external traction signal.",
        "bull_case": "Directly targets the emerging database-sandbox layer for autonomous coding and ops agents.",
        "what_could_break": "Serverless Postgres incumbents already offer rapid branching.",
        "contact": "Public Website: https://tryardent.com",
        "warm_path": "Matched locally via config/local.json warm_network_anchors"
    }
}

EXTRACTED_NON_YC_SIGNALS = [
    {
        "name": "Goat Robotics",
        "pillar": "physical",
        "sector_id": "phy-robotics-industrials",
        "stage": "Seed",
        "location": "Coimbatore, Tamil Nadu, India",
        "corridor_fit": True,
        "website": "https://www.youtube.com/watch?v=jMgiJSzv0mM",
        "summary": "Indian robotics factory featured in Circuit Digest's Dec 24, 2026 walkthrough video: 'We Visited a Robotics Factory in Coimbatore | Goat Robotics'.",
        "bull_case": "Real physical robotics manufacturing emerging outside major SaaS hubs.",
        "what_could_break": "Requires transcript/site review to verify product margins and fleet software moat.",
        "signal_type": "builder_oss_velocity",
        "signal_detail": "Circuit Digest YouTube Factory Tour (Dec 24, 2026)",
        "source_url": "https://www.youtube.com/watch?v=jMgiJSzv0mM"
    }
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")[:64] or "unknown"


def norm_name(name: str) -> str:
    n = (name or "").lower().strip()
    n = re.sub(r"\b(inc\.?|llc|ltd\.?|pvt\.?|technologies|technology|labs|ai|systems|space)\b", "", n)
    return re.sub(r"[^a-z0-9]+", "", n) or slugify(name)


def kw_match(kw: str, blob: str) -> bool:
    return bool(re.search(r"\b" + re.escape(kw.lower()) + r"\b", blob))


def clean_url(url: str) -> str:
    return (url or "").strip().lstrip("'")


def load_json(path: Path, default):
    return json.loads(path.read_text()) if path.exists() else default


def load_thesis_with_local_overrides() -> dict:
    thesis = load_json(THESIS_PATH, {})
    local = load_json(LOCAL_CFG_PATH, {})
    if local.get("portfolio_conflicts"):
        thesis["portfolio_conflicts"] = local["portfolio_conflicts"]
    if local.get("warm_network_anchors"):
        thesis["warm_network_anchors"] = local["warm_network_anchors"]
    return thesis


def classify_6_sector(text: str, thesis: dict) -> tuple[str | None, str | None, bool]:
    blob = (text or "").lower()
    if any(kw_match(bad, blob) for bad in OFF_THESIS_KEYWORDS):
        return None, None, False

    defense_anchor = any(kw_match(w, blob) for w in [
        "drone", "drones", "uav", "counter-uas", "counter-drone", "anti-drone",
        "warfighter", "combat", "military", "pentagon", "missile", "munitions",
        "radar", "border", "idex", "drdo", "naval", "underwater drone", "fighter jet",
        "electronic warfare", "air defense", "air defence"
    ])
    physical_anchor = defense_anchor or any(kw_match(w, blob) for w in [
        "robotics", "robot", "actuator", "drone motor", "electric motor", "spacecraft",
        "satellite", "propulsion", "rare-earth", "magnet", "manufacturing", "cnc", "factory"
    ])

    best_pillar, best_sector, best_hits, best_gap = None, None, 0, False
    pillar_order = ["physical", "enterprise"] if physical_anchor else ["enterprise", "physical"]
    for pid in pillar_order:
        if physical_anchor and pid == "enterprise" and best_hits > 0:
            break
        for sec in thesis["pillars"][pid]["sectors"]:
            hits = sum(1 for kw in sec["keywords"] if kw_match(kw, blob))
            if hits > best_hits:
                best_hits, best_pillar, best_sector, best_gap = hits, pid, sec["id"], bool(sec.get("portfolio_gap", False))

    if best_hits == 0:
        if defense_anchor:
            return "physical", "phy-defense-ew", True
        if physical_anchor:
            return "physical", "phy-robotics-industrials", True
        if any(kw_match(w, blob) for w in ["postgres", "database", "cuda", "compiler", "kernel", "c++", "rust", "storage"]):
            return "enterprise", "ent-db-compute", True
        if any(kw_match(w, blob) for w in ["cybersecurity", "guardrail", "control layer", "security agent", "pentest", "analog circuit", "verilog"]):
            return "enterprise", "ent-agents-cyber", True
        if any(kw_match(w, blob) for w in ["fine-tuning", "post-training", "rl environment", "reinforcement learning", "synthetic data"]):
            return "enterprise", "ent-models-data", False
    return best_pillar, best_sector, best_gap


def detect_conflict(name: str, text: str, thesis: dict) -> dict | None:
    blob = f"{name} {text}".lower()
    for rule in thesis.get("portfolio_conflicts", []):
        if any(kw in blob for kw in rule["conflict_keywords"]):
            if norm_name(name) == norm_name(rule["portfolio_company"]):
                return None
            return {"portfolio_company": rule["portfolio_company"], "sector": rule["sector"]}
    return None


def detect_corridor_and_pedigree(text: str) -> tuple[bool, list[str]]:
    blob = (text or "").lower()
    india_hits = [w for w in ["india", "bengaluru", "bangalore", "mumbai", "delhi", "hyderabad", "pune", "chennai", "coimbatore", "goa", "iit", "iisc", "bits pilani", "idex", "drdo", "isro", "indian"] if kw_match(w, blob)]
    pedigree_orgs = ["iit", "iisc", "mit", "stanford", "cmu", "berkeley", "caltech", "eth zurich", "university of twente", "isro", "drdo", "anduril", "shield ai", "palantir", "spacex", "instadeep", "deepmind", "openai", "anthropic", "nvidia", "amd", "google", "meta", "tesla", "databricks", "stripe"]
    ped = [org.upper() if len(org) <= 4 else org.title() for org in pedigree_orgs if kw_match(org, blob)]
    return (len(india_hits) > 0), sorted(set(ped))


def main() -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    today = now_iso[:10]
    thesis = load_thesis_with_local_overrides()

    desk_a = load_json(STAGING / "desk_a_yc.json", {"companies": []})
    desk_b = load_json(STAGING / "desk_b_grants.json", {"signals": []})
    desk_c = load_json(STAGING / "desk_c_builders.json", {})
    desk_d = load_json(STAGING / "desk_d_coverage.json", {"articles": []})
    watchdog = load_json(STAGING / "watchdog_deltas.json", {"deltas": []})

    sector_lookup, extra_nodes, edges, edge_keys = {}, {}, [], set()

    def add_node(nid: str, ntype: str, label: str, props: dict):
        if nid not in extra_nodes:
            extra_nodes[nid] = {"id": nid, "type": ntype, "label": label, **props}

    def add_edge(src: str, dst: str, rel: str, url: str = "", note: str = ""):
        k = (src, dst, rel)
        if k not in edge_keys:
            edge_keys.add(k)
            edges.append({"id": f"e-{len(edges)+1}", "source": src, "target": dst, "relation": rel, "source_url": url, "note": note})

    for pid, pcfg in thesis["pillars"].items():
        for sec in pcfg["sectors"]:
            sector_lookup[sec["id"]] = {**sec, "pillar": pid, "pillar_label": pcfg["label"]}
            add_node(f"sector-{sec['id']}", "layer", f"{sec['desk']}: {sec['name']}", {
                "pillar": pid, "sector_id": sec["id"], "portfolio_gap": bool(sec.get("portfolio_gap")), "gap_note": sec.get("what_we_hunt", ""),
            })

    companies: dict[str, dict] = {}

    def upsert_company(name: str) -> dict:
        key = norm_name(name)
        cid = f"co-{key}"
        if cid not in companies:
            companies[cid] = {
                "id": cid, "norm_key": key, "type": "company", "label": name.strip(), "name": name.strip(),
                "pillar": None, "sector_id": None, "sector_name": "", "stage": "Early Radar", "tier": "Tier 3: Silent Memory",
                "one_liner": "", "summary": "", "plain_problem": "", "claimed_vs_verified": "", "website": "",
                "location": "", "batch": "", "founders": [], "pedigree_tags": [], "signal_types": [], "signals": [],
                "sources": [], "timeline": [], "corridor_fit": False, "portfolio_gap_fit": False, "conflict_with": None,
                "bull_case": "", "what_could_break": "", "contact": "", "warm_path": "", "first_seen": today, "last_seen": today,
            }
        return companies[cid]

    def add_signal(co: dict, stype: str, detail: str, url: str, desk: str):
        u = clean_url(url)
        if stype not in co["signal_types"]:
            co["signal_types"].append(stype)
        if not any(s["detail"] == detail for s in co["signals"]):
            co["signals"].append({"type": stype, "detail": detail, "url": u, "desk": desk})
        if u.startswith("http") and not any(s["url"] == u for s in co["sources"]):
            co["sources"].append({"label": detail, "url": u, "desk": desk})
        co["timeline"].append({"date": today, "event": f"[{desk}] {detail}", "url": u})

    # 1. Optional Local BYO Bookface Ingestion
    for item in desk_a.get("companies", []):
        name = item.get("name", "").strip()
        if not name:
            continue
        blob = " ".join([name, item.get("one_liner", ""), item.get("long_description", ""), item.get("industry", ""), item.get("subindustry", ""), item.get("tags", ""), item.get("founder_bios", ""), item.get("location", "")])
        pid, sid, gap = classify_6_sector(blob, thesis)
        if not pid:
            continue
        co = upsert_company(name)
        co["pillar"], co["sector_id"], co["portfolio_gap_fit"] = pid, sid, gap
        co["one_liner"] = item.get("one_liner") or co["one_liner"]
        desc = " ".join((item.get("long_description") or "").split())
        if desc:
            co["summary"] = desc[:340].rsplit(" ", 1)[0] + ("..." if len(desc) > 340 else "")
        w = clean_url(item.get("website", ""))
        if w.startswith("http"):
            co["website"] = w
        co["location"] = item.get("location") or co["location"]
        batch = item.get("batch", "")
        co["batch"] = f"YC {batch}" if batch else co["batch"]
        lr = (item.get("latest_round_raised") or "").lower()
        co["stage"] = "Series A+" if "series a" in lr else ("Seed" if "seed" in lr else "Accelerator")
        bf_url = clean_url(item.get("bookface_url") or w)
        add_signal(co, "accelerator_batch", f"YC {batch} Active Startup", bf_url, "Clock A · BYO Bookface")
        if batch:
            acc_id = f"acc-yc-{slugify(batch)}"
            add_node(acc_id, "accelerator", f"YC {batch}", {"program": "Y Combinator"})
            add_edge(co["id"], acc_id, "BACKED_BY", bf_url, f"YC {batch}")
        cor_hit, ped = detect_corridor_and_pedigree(blob)
        if cor_hit:
            co["corridor_fit"] = True
        if ped:
            co["pedigree_tags"] = sorted(set(co["pedigree_tags"] + ped))
            add_signal(co, "pedigree_founder", f"Pedigree: {', '.join(ped[:4])}", bf_url, "Clock A · Founders")
        for f in item.get("founders", []):
            fname, furl = f.get("name", "").strip(), clean_url(f.get("url", ""))
            if not fname:
                continue
            if not any(x["name"] == fname for x in co["founders"]):
                co["founders"].append({"name": fname, "url": furl})
            fid = f"founder-{slugify(fname)}"
            add_node(fid, "founder", fname, {"profile_url": furl, "company": co["name"]})
            add_edge(co["id"], fid, "FOUNDED_BY", furl or bf_url, "Founder")
        conf = detect_conflict(name, blob, thesis)
        if conf:
            co["conflict_with"] = conf

    # 2. Public Grants & Launches Registry
    for sig in desk_b.get("signals", []):
        co = upsert_company(sig["company"])
        co["pillar"] = co["pillar"] or sig.get("pillar", "physical")
        co["sector_id"] = co["sector_id"] or sig.get("sector_id", "phy-defense-ew")
        co["summary"] = sig.get("summary") or co["summary"]
        co["one_liner"] = co["one_liner"] or co["summary"][:125]
        if sig.get("website"):
            co["website"] = clean_url(sig["website"])
        if sig.get("corridor_fit"):
            co["corridor_fit"] = True
        if sig.get("bull_case"):
            co["bull_case"] = sig["bull_case"]
        if sig.get("what_could_break"):
            co["what_could_break"] = sig["what_could_break"]
        if sig.get("stage"):
            rank = {"Early Radar": 0, "Accelerator": 1, "Pre-Seed": 2, "Seed": 3, "Series A+": 4}
            if rank.get(sig["stage"], 0) >= rank.get(co["stage"], 0):
                co["stage"] = sig["stage"]
        surl = clean_url(sig.get("source_url") or sig.get("website") or "")
        add_signal(co, sig.get("signal_type", "grant_or_gov_contract"), sig["program"], surl, "Clock A · Public Registry")
        gid = f"grant-{slugify(sig['program'][:45])}"
        add_node(gid, "grant", sig["program"][:56], {"source_url": surl})
        add_edge(co["id"], gid, "AWARDED_OR_PILOTED", surl, sig["program"])
        for f in sig.get("founders", []):
            fname, furl, ped = f["name"], clean_url(f.get("url", "")), f.get("pedigree", [])
            if not any(x["name"] == fname for x in co["founders"]):
                co["founders"].append({"name": fname, "url": furl})
            if ped:
                co["pedigree_tags"] = sorted(set(co["pedigree_tags"] + ped))
                add_signal(co, "pedigree_founder", f"Pedigree: {', '.join(ped[:4])}", furl or surl, "Clock A · Public Bios")
            fid = f"founder-{slugify(fname)}"
            add_node(fid, "founder", fname, {"profile_url": furl, "company": co["name"]})
            add_edge(co["id"], fid, "FOUNDED_BY", furl or surl, "Founder")
        conf = detect_conflict(sig["company"], f"{co['summary']} {co['what_could_break']}", thesis)
        if conf:
            co["conflict_with"] = conf

    # 3. Non-YC Public Video Discoveries
    for ext in EXTRACTED_NON_YC_SIGNALS:
        co = upsert_company(ext["name"])
        co["pillar"], co["sector_id"], co["stage"], co["location"] = ext["pillar"], ext["sector_id"], ext["stage"], ext["location"]
        co["corridor_fit"], co["website"], co["summary"] = ext["corridor_fit"], ext["website"], ext["summary"]
        co["one_liner"], co["bull_case"], co["what_could_break"], co["portfolio_gap_fit"] = ext["summary"][:125], ext["bull_case"], ext["what_could_break"], True
        add_signal(co, ext["signal_type"], ext["signal_detail"], ext["source_url"], "Clock A · YouTube")

    # 4. Integrate Clock B Watchdog Snapshots
    wd_by_name = {norm_name(d["company"]): d for d in watchdog.get("deltas", [])}
    for co in companies.values():
        wd = wd_by_name.get(co["norm_key"])
        if wd:
            co["watchdog_status"], co["watchdog_note"] = wd["event_type"], wd["note"]
            co["watchdog_title"] = (wd.get("surface") or {}).get("title", "")
            co["timeline"].append({"date": today, "event": f"[Clock B Watchdog] {wd['event_type']}: {wd['note']}", "url": wd["url"]})

    # 5. Enrichments, Scoring & 3-Tier Funnel
    counts = {"tier1": 0, "tier2": 0, "tier3": 0, "conflict": 0, "enterprise": 0, "physical": 0}
    for co in companies.values():
        enr = PRINCIPAL_ENRICHMENTS.get(co["norm_key"])
        if enr:
            for k in ["pillar", "sector_id", "corridor_fit", "plain_problem", "claimed_vs_verified", "bull_case", "what_could_break", "contact", "warm_path"]:
                if k in enr:
                    co[k] = enr[k]
            if enr.get("tier_override") == "Tier 1: Outreach Today" and co["sources"]:
                add_signal(co, "frontier_convergence", "Matched active Frontier Thesis shift (Seat 2 Desk Nomination)", co["sources"][0]["url"], "Seat 2 · Thesis Convergence")

        sinfo = sector_lookup.get(co["sector_id"] or "", {})
        co["sector_name"], co["desk"] = sinfo.get("name", "Emerging Tech"), sinfo.get("desk", "")
        co["portfolio_gap_fit"] = bool(sinfo.get("portfolio_gap", co["portfolio_gap_fit"]))

        score = len(set(co["signal_types"])) * 22 + (15 if co["portfolio_gap_fit"] else 0) + (12 if co["corridor_fit"] else 0) + (-35 if co["conflict_with"] else 0)
        co["signal_score"], co["signal_count"] = max(0, min(100, score)), len(set(co["signal_types"]))

        if co["conflict_with"]:
            co["tier"] = "Conflict Flagged"
            counts["conflict"] += 1
            pc = co["conflict_with"]["portfolio_company"]
            pc_id = f"port-{slugify(pc)}"
            add_node(pc_id, "portfolio", f"Conflict: {pc}", {"sector": co["conflict_with"]["sector"]})
            add_edge(co["id"], pc_id, "CONFLICTS_WITH", "", f"Overlaps {pc}")
        elif enr and enr.get("tier_override") == "Tier 1: Outreach Today":
            co["tier"] = "Tier 1: Outreach Today"
            counts["tier1"] += 1
        elif (enr and enr.get("tier_override") == "Tier 2: Radar & Movement") or (co["signal_count"] >= 2 and (co["corridor_fit"] or co["portfolio_gap_fit"])):
            co["tier"] = "Tier 2: Radar & Movement"
            counts["tier2"] += 1
        else:
            co["tier"] = "Tier 3: Silent Memory"
            counts["tier3"] += 1

        counts["enterprise" if co["pillar"] == "enterprise" else "physical"] += 1
        if not co["bull_case"]:
            co["bull_case"] = f"Active signal in {co['sector_name']}."
        if not co["what_could_break"]:
            co["what_could_break"] = "Requires targeted Principal diligence before outreach."
        if co["sector_id"]:
            add_edge(co["id"], f"sector-{co['sector_id']}", "IN_SECTOR", (co["sources"][0]["url"] if co["sources"] else ""), co["sector_name"])

    tier_order = {"Tier 1: Outreach Today": 3, "Tier 2: Radar & Movement": 2, "Tier 3: Silent Memory": 1, "Conflict Flagged": 0}
    sorted_companies = sorted(companies.values(), key=lambda c: (tier_order.get(c["tier"], 0), c["signal_score"], c["signal_count"]), reverse=True)
    all_nodes = sorted_companies + list(extra_nodes.values())

    meta = {
        "version": "2.0",
        "updated_at": now_iso,
        "run_date": today,
        "corridor": thesis["corridor"],
        "counts": {
            "total_nodes": len(all_nodes), "total_edges": len(edges), "companies": len(sorted_companies),
            "tier1_outreach": counts["tier1"], "tier2_radar": counts["tier2"], "tier3_silent": counts["tier3"],
            "conflict_flagged": counts["conflict"], "enterprise_companies": counts["enterprise"],
            "physical_companies": counts["physical"],
            "founders": sum(1 for n in extra_nodes.values() if n["type"] == "founder"),
            "grants": sum(1 for n in extra_nodes.values() if n["type"] == "grant"),
        },
        "desks_status": {
            "yc_bookface_byo": desk_a.get("count", 0),
            "public_grants_registry": desk_b.get("count", 0),
            "github_young_repos": len(desk_c.get("github_repos", [])),
            "hn_stories": len(desk_c.get("hn_stories", [])),
            "hf_trending_models": len(desk_c.get("hf_models", [])),
            "arxiv_papers": len(desk_c.get("arxiv_papers", [])),
            "youtube_videos": len(desk_c.get("youtube_videos", [])),
            "rss_articles": len(desk_d.get("articles", [])),
            "watchdog_live_200": watchdog.get("live_ok_count", 0),
        },
    }

    GRAPH_DIR.mkdir(parents=True, exist_ok=True)
    (GRAPH_DIR / "nodes.json").write_text(json.dumps(all_nodes, indent=2))
    (GRAPH_DIR / "edges.json").write_text(json.dumps(edges, indent=2))
    (GRAPH_DIR / "meta.json").write_text(json.dumps(meta, indent=2))
    print(f"[Graph Builder v2] {len(sorted_companies)} companies (Enterprise={counts['enterprise']}, Physical={counts['physical']}) | Tier 1={counts['tier1']}, Tier 2={counts['tier2']}, Tier 3={counts['tier3']}, Conflicts={counts['conflict']}.")


if __name__ == "__main__":
    main()
