#!/usr/bin/env python3
"""
Clock A — Public Sovereign Grants, Launches & Ecosystem Catalysts Registry
Contains strictly public, primary-source-linked records (zero private Bookface data or personal emails).
Users running their own local Bookface CLI (`scripts/gather_yc.py`) merge live private cohort records locally.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_GRANTS = ROOT / "staging" / "desk_b_grants.json"
OUT_CATALYSTS = ROOT / "staging" / "desk_e_catalysts.json"


VERIFIED_PUBLIC_SIGNALS = [
    {
        "company": "Stacktrace",
        "pillar": "enterprise",
        "sector_id": "ent-agents-cyber",
        "stage": "Accelerator",
        "signal_type": "accelerator_batch",
        "program": "Public Launch — Real-Time Control & Guardrails for AI Agents",
        "corridor_fit": True,
        "founders": [
            {"name": "Stacktrace Founding Team", "pedigree": ["Enterprise Infra & Security"], "url": "https://stacktrace.ai"}
        ],
        "summary": "Real-time steering, action inspection, and policy guardrails for autonomous AI coding and enterprise agents.",
        "bull_case": "Hits the Dec 2026–2027 Agent Governance & Cyber inflection; complements tool-calling plumbing with runtime enforcement.",
        "what_could_break": "Frontier labs and cloud gateways may bundle simple guardrails natively.",
        "source_url": "https://stacktrace.ai",
        "website": "https://stacktrace.ai"
    },
    {
        "company": "ByteAsk",
        "pillar": "enterprise",
        "sector_id": "ent-db-compute",
        "stage": "Accelerator",
        "signal_type": "accelerator_batch",
        "program": "Public Launch — AI Coding Agent for C, C++ & CUDA Verification",
        "corridor_fit": True,
        "founders": [
            {"name": "ByteAsk Founding Team", "pedigree": ["Low-Level Systems & Compilers"], "url": "https://byteask.ai/"}
        ],
        "summary": "AI coding agent and software factory for high-performance C, C++, and CUDA that compiles, debugs, and verifies its own work.",
        "bull_case": "Deep systems verification loop rather than a thin web-app wrapper; aligned with GPU compiler/kernel verification frontier.",
        "what_could_break": "Rapid quarterly improvements in general frontier coding agents.",
        "source_url": "https://byteask.ai/",
        "website": "https://byteask.ai/"
    },
    {
        "company": "Ardent",
        "pillar": "enterprise",
        "sector_id": "ent-db-compute",
        "stage": "Accelerator",
        "signal_type": "accelerator_batch",
        "program": "Public Launch — Database Sandboxes for AI Agents",
        "corridor_fit": True,
        "founders": [],
        "summary": "Instant isolated database sandboxes engineered for autonomous AI agents running parallel code and workflow tests.",
        "bull_case": "Directly targets the emerging agent-native database state layer.",
        "what_could_break": "Serverless Postgres incumbents already offer rapid database branching.",
        "source_url": "https://tryardent.com",
        "website": "https://tryardent.com"
    },
    {
        "company": "Degla Inc",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "stage": "Accelerator",
        "signal_type": "grant_or_gov_contract",
        "program": "Launch YC — Onboard Offline NVIDIA Jetson Autonomy Software",
        "corridor_fit": True,
        "founders": [
            {"name": "Pratik Phadte", "pedigree": ["University of Twente", "Embedded Systems"], "url": "https://github.com/pratikPhadte"},
            {"name": "Aziz Hanafi", "pedigree": ["MIT", "InstaDeep"], "url": "https://degla.ai"}
        ],
        "summary": "Onboard vision-language autonomy software running locally on NVIDIA Jetson so drones understand spoken instructions and complete missions offline without cloud inference.",
        "bull_case": "Hardware-agnostic autonomy software layer solving GPS/RF/satellite-denied flight across border security and public safety.",
        "what_could_break": "Onboard VLM latency vs. 30Hz flight-control loops; small-target outdoor false alarms; paid contract conversion vs. unpaid pilots.",
        "source_url": "https://www.ycombinator.com/launches/XEX-degla-your-intent-onboard-autonomous-execution",
        "website": "https://degla.ai"
    },
    {
        "company": "Surtr Defense Systems",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "stage": "Seed",
        "signal_type": "early_coverage",
        "program": "Hardware-Agnostic Counter-UAS Operating System",
        "corridor_fit": True,
        "founders": [],
        "summary": "Hardware-agnostic operating system fusing radars, cameras, and RF sensors into one counter-drone air-defence picture.",
        "bull_case": "Software-first sensor fusion layer avoids commoditized airframe manufacturing.",
        "what_could_break": "Competing with entrenched defence primes on classified radar API integrations.",
        "source_url": "https://surtrdefense.com",
        "website": "https://surtrdefense.com"
    },
    {
        "company": "Vernius Systems",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "stage": "Accelerator",
        "signal_type": "early_coverage",
        "program": "Low-Cost Radar Seekers for Counter-UAS Interceptors",
        "corridor_fit": False,
        "summary": "Low-cost radar seekers turning commodity drones into autonomous counter-UAS interceptors.",
        "bull_case": "Addresses asymmetric air-defence cost math (cheap interceptors vs. low-cost enemy drones).",
        "what_could_break": "Export/ITAR licensing and converting early interest into binding deliveries.",
        "source_url": "https://vernius.systems",
        "website": "https://vernius.systems"
    },
    {
        "company": "Open Actuation",
        "pillar": "physical",
        "sector_id": "phy-robotics-industrials",
        "stage": "Accelerator",
        "signal_type": "early_coverage",
        "program": "Quick-Turn Non-Chinese Robot Actuators & Drone Motors",
        "corridor_fit": False,
        "summary": "Purpose-built, quick-turn robot actuators and drone motors engineered outside Chinese supply chains.",
        "bull_case": "Rides mandatory non-Chinese drone/robotics BOM rules across US and allied procurement.",
        "what_could_break": "Gross-margin compression during hardware scale-up.",
        "source_url": "https://openactuation.com",
        "website": "https://openactuation.com"
    },
    {
        "company": "ChemPilot.ai",
        "pillar": "physical",
        "sector_id": "phy-space-materials",
        "stage": "Accelerator",
        "signal_type": "accelerator_batch",
        "program": "AI Defense Materials Discovery (Conflict-Filter Test Case)",
        "corridor_fit": False,
        "summary": "AI-accelerated discovery for defense materials and specialty chemicals.",
        "bull_case": "Strong AI-for-materials tailwind.",
        "what_could_break": "Triggers example portfolio conflict rule for AI materials discovery.",
        "source_url": "https://www.ycombinator.com/companies",
        "website": "https://www.ycombinator.com/companies"
    },
    {
        "company": "GalaxEye Space",
        "pillar": "physical",
        "sector_id": "phy-space-materials",
        "stage": "Seed",
        "signal_type": "grant_or_gov_contract",
        "program": "IIT Madras Spinout — Synchronized SAR + Optical Earth-Imaging Satellite",
        "corridor_fit": True,
        "founders": [
            {"name": "Suyash Singh", "pedigree": ["IIT Madras"], "url": "https://galaxeye.space"}
        ],
        "summary": "Synchronized SAR + multi-spectral optical Earth-imaging satellites (Mission Drishti) seeing through clouds and darkness.",
        "bull_case": "All-weather orbital ISR fusion.",
        "what_could_break": "Triggers example portfolio conflict rule for Earth-imaging satellites.",
        "source_url": "https://galaxeye.space",
        "website": "https://galaxeye.space"
    },
    {
        "company": "Constelli",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "stage": "Seed",
        "signal_type": "grant_or_gov_contract",
        "program": "India iDEX — Radar & Electronic Warfare Signal Processing",
        "corridor_fit": True,
        "summary": "Hyderabad deep-tech company building radar simulators, EW signal processing, and RF testing software for defence primes.",
        "bull_case": "High-margin DSP software IP inside the electronic warfare stack.",
        "what_could_break": "Long defence prime integration cycles.",
        "source_url": "https://constelli.com",
        "website": "https://constelli.com"
    },
    {
        "company": "Astrome Technologies",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "stage": "Series A+",
        "signal_type": "grant_or_gov_contract",
        "program": "IISc Bengaluru Spinout + iDEX — Jam-Proof Millimeter-Wave Comms",
        "corridor_fit": True,
        "summary": "IISc Bengaluru deep-tech spinout building patented millimeter-wave wireless backhaul and jam-resistant defence communication radios.",
        "bull_case": "Deep patented RF/antenna IP validated by Indian Army & Navy iDEX programs.",
        "what_could_break": "Hardware manufacturing scale-up and government working-capital cycles.",
        "source_url": "https://astrome.co",
        "website": "https://astrome.co"
    },
    {
        "company": "EyeROV",
        "pillar": "physical",
        "sector_id": "phy-defense-ew",
        "stage": "Pre-Seed",
        "signal_type": "grant_or_gov_contract",
        "program": "iDEX Naval Grant — Autonomous Underwater ROVs",
        "corridor_fit": True,
        "summary": "Underwater remotely operated vehicles and marine drones for dam/port inspection and naval mine countermeasures.",
        "bull_case": "Dual-use infrastructure inspection revenue cushions slow naval procurement.",
        "what_could_break": "Transitioning from tethered ROVs to fully autonomous UUVs.",
        "source_url": "https://eyerov.com",
        "website": "https://eyerov.com"
    },
    {
        "company": "EtherealX",
        "pillar": "physical",
        "sector_id": "phy-space-materials",
        "stage": "Seed",
        "signal_type": "early_coverage",
        "program": "Bengaluru Deep Tech — Reusable Launch Vehicle & Propulsion",
        "corridor_fit": True,
        "summary": "Ex-ISRO engineers in Bengaluru developing a reusable launch vehicle and proprietary liquid rocket propulsion.",
        "bull_case": "Indigenous propulsion engineering talent.",
        "what_could_break": "Triggers example portfolio conflict rule for aerospace propulsion + high capex.",
        "source_url": "https://etherealx.space",
        "website": "https://etherealx.space"
    }
]


POLICY_CATALYSTS = [
    {
        "id": "cat-op-sindoor",
        "title": "India FY 2026–27 Domestic Defence Capex & Asymmetric Drone Shift",
        "region": "India",
        "date": "2026-02-01",
        "impacted_sectors": ["phy-defense-ew", "phy-robotics-industrials"],
        "summary": "Record domestic capital acquisition budgets and Positive Indigenisation Lists accelerate demand for non-Chinese autonomy and counter-drone systems.",
        "source_url": "https://www.mod.gov.in"
    },
    {
        "id": "cat-dap-china-ban",
        "title": "Zero-Chinese-Component Mandates (India DAP & US NDAA)",
        "region": "India & US",
        "date": "2026-06-01",
        "impacted_sectors": ["phy-robotics-industrials", "phy-defense-ew"],
        "summary": "Strict bans on Chinese motors, actuators, batteries, and flight controllers wipe out kit assemblers and create structural demand for domestic components.",
        "source_url": "https://idex.gov.in"
    },
    {
        "id": "cat-agent-cyber-2027",
        "title": "December 2026 AI Cyber Surge & Enterprise Agent Governance",
        "region": "Global / India",
        "date": "2026-12-23",
        "impacted_sectors": ["ent-agents-cyber", "ent-db-compute"],
        "summary": "Cloudflare's 3,000% cyberattack response jump, MeitY's proposed agent payment/data rules, and new pentesting repos force enterprises to adopt runtime agent guardrails.",
        "source_url": "https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/"
    }
]


def main() -> None:
    now = datetime.now(timezone.utc).isoformat()
    OUT_GRANTS.parent.mkdir(parents=True, exist_ok=True)
    OUT_GRANTS.write_text(json.dumps({
        "desk": "clock_a_public_grants",
        "collected_at": now,
        "count": len(VERIFIED_PUBLIC_SIGNALS),
        "signals": VERIFIED_PUBLIC_SIGNALS,
    }, indent=2))
    OUT_CATALYSTS.write_text(json.dumps({
        "desk": "clock_a_catalysts",
        "collected_at": now,
        "count": len(POLICY_CATALYSTS),
        "catalysts": POLICY_CATALYSTS,
    }, indent=2))
    print(f"[Clock A — Public Grants & Catalysts] Loaded {len(VERIFIED_PUBLIC_SIGNALS)} public signals and {len(POLICY_CATALYSTS)} catalysts.")


if __name__ == "__main__":
    main()
