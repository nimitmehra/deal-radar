# Deal Radar v2.0 — System Architecture (HLD & LLD)

Modeled directly on the proven operational lessons of `china-tracker` (parallel specialist desks + competing-thesis ledgers + blind `PASS/FLAG` verifier), `nse-tracker` (node tiering + scout cards + private/public split), `hive-mind` v4.1 (2-part default + earned depth), and `crypto-tracker` ("teach first, zero jargon, claimed vs. verified, narrative lifecycles").

---

## 1. Core Architectural Split
- **Python does everything with an exact answer (`scripts/`):** API/RSS/YouTube/Reddit/Bookface fetching, `<6mo` GitHub star-velocity math (`stars/week`), website & careers-page SHA-256 state diffing, domain deduplication, and deterministic portfolio-conflict checks.
- **Isolated AI Agents do everything requiring judgment (`skills/` + `runners/`):** Synthesizing frontier debates into theses, linking new startups to unsolved problems, enriching founder/traction dossiers, writing plain-English scout cards, and running blind adversarial verification.

---

## 2. Balanced 50/50 Six-Sector Coverage
Protected quota across every run so loud AI wrappers never drown out quiet industrial/motor builders, and defense never crowds out databases/enterprise AI:

### Pillar A — Enterprise AI, Databases & Cyber (50% Protected Quota)
- **Desk A (`ent-models-data`):** Models, Post-Training & RL Data Layer (`arXiv`, `r/LocalLLaMA`, `Hugging Face` trending weights, `Mercor/Scale/Surge` RL-gym hiring shifts).
- **Desk B (`ent-db-compute`):** Databases, Storage, Kernels & Compute Infra (`Hacker News`, `r/Database`, `GPU MODE`, `PGConf/OSDI`, `<6mo` GitHub star velocity).
- **Desk C (`ent-agents-cyber`):** Enterprise Agents, DevTools & Cyber Governance (`Bookface` internal + `Launch YC`, `Product Hunt`, `Black Hat Arsenal`/`Nullcon`, `r/netsec`, enterprise `/subprocessors`).

### Pillar B — Physical Deep Tech, Industrials, Space & Defense (50% Protected Quota)
- **Desk D (`phy-defense-ew`):** Defense, EW & Battlefield Systems (Ukraine `Brave1` & Iran/West Asia teardowns, `r/CredibleDefense`, `iDEX/ADITI`, `Pentagon Drone Dominance`, `CPPP/SAM.gov`).
- **Desk E (`phy-space-materials`):** Space, Aero & Specialty/Chip Materials (`IN-SPACe`, `SmallSat/BSX`, `ARPA-E/NASA SBIR`, `SEMICON`, `IITM/IISc/MIT` spinouts).
- **Desk F (`phy-robotics-industrials`):** Robotics, Industrial Machinery, Motors & Hardware (`@RuntimeBRT`, `Circuit Digest`, `Core Memory`, `IMTEX`, `electronica India`, `r/robotics`, `r/PLC`, `HAX`).

---

## 3. Dual Input Clocks & Persistent Memory (`graph/`)
1. **Clock A — Ecosystem Radar (`scripts/gather_*.py`, daily):** Wide discovery across forums, papers, models, video channels, repos, cohorts, and press → writes raw URL-stamped records to `staging/`.
2. **Clock B — Entity Watchdog (`scripts/gather_watchdog.py`, weekly):** Polls every tracked Tier-1/Tier-2 startup's homepage, `/careers`, and GitHub org, compares against `graph/snapshots/`, and emits `COMPANY_DELTA` events (`PIVOT_DETECTED`, `HIRING_SIGNAL`, `CONTENT_EXPANSION`, `STALLED_12M`) even when there is zero press.
3. **Two Linked Persistent Stores:**
   - `graph/theses.json`: Living Problem & Thesis Ledger (`Frontier` → `Early Builders` → `Budget Unlocked` → `Crowded` → `Dead`).
   - `graph/nodes.json` + `edges.json`: Entity Graph with **3-Tier Node Tiering** (`Tier 1: Outreach Today [1–3 max]`, `Tier 2: Radar & Movement`, `Tier 3: Silent Graph Memory`, plus `Conflict Flagged`) and append-only `timeline[]` per startup.

---

## 4. The 7-Seat Virtual VC Agent Team (`skills/`)
Each agent uses an isolated scratch directory (`staging/scratch/<seat>/`):
1. **Seat 1 — Graph Librarian (`skills/01-librarian-triage.md`):** Entity resolution, `NEW_STARTUP` vs. `COMPANY_DELTA` vs. `THESIS_SHIFT`, Tier 3/2/1 funnel.
2. **Seat 2 — Six Specialist Sector Desks (`skills/02-sector-desks.md`):** Parallel analysis of each sector's raw signals against `theses.json`.
3. **Seat 3 — Skeptical Deal Principal (`skills/03-deal-principal.md`):** Triggered *only* on today's 1–3 Tier-1 promotions. Pulls founder pedigree (GitHub/Scholar/DIN), claimed vs. verified traction, 2 killer technical questions, verified contact (`email` / `Bookface` / `X`), and warm intro path.
4. **Seat 4 — Managing Editor (`skills/04-managing-editor.md`):** Writes the **Everyday 1-Page Action Sheet** (`briefs/YYYY-MM-DD-daily-sheet.{md,html}`):
   - *Section 1:* Outreach Today (1–3 full Scout Cards, 50/50 balanced, Teach-First plain English).
   - *Section 2:* Tracked Company Movement (2-bullet deltas from Clock B Watchdog).
   - *Section 3:* Frontier & Thesis Pulse (50/50 Enterprise & Physical shifts).
5. **Seat 5 — Blind Adversarial Auditor (`skills/05-blind-verifier.md`):** Isolated blind agent seeing *only* the drafted Daily Sheet + raw `staging/` sources + `config/thesis.json`. Runs 4 kill tests (*Exaggeration, Wrapper/Chinese-Kit, Stale Round, Portfolio Conflict*) and stamps `PASS` or `FLAG` into `state/runs.json`.
