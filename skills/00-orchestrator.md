# `/deal-radar` — Master 7-Seat Venture Intelligence Orchestrator (`00-orchestrator.md`)

Run the end-to-end daily/weekly Venture Intelligence Harness across **6 balanced 50/50 sectors** (3 Enterprise AI/DB/Cyber · 3 Defense/Space/Robotics/Industrials).

## Non-Negotiable Rules
1. **Python first, Agents second:** Run `scripts/run_collectors.py` first so deterministic Python pulls raw APIs/Bookface/RSS/Reddit/YouTube/GitHub-Velocity + Clock B Watchdog website diffs into `staging/`.
2. **Isolated Scratch Folders:** Every agent seat writes intermediate notes ONLY to its own `staging/scratch/<seat_name>/` folder. The Blind Verifier (`05-blind-verifier.md`) is strictly forbidden from reading `staging/scratch/` of Seats 1–4.
3. **50/50 Protected Quota:** Enterprise (`ent-*`) and Physical Deep Tech (`phy-*`) each receive 50% protected coverage across Thesis Pulse and Tier-1 Outreach Cards.
4. **Hard Cap on Tier-1 Outreach:** Promote **1 to 3 companies MAX** per Daily Action Sheet so every surfaced founder is genuinely actionable today.

## Execution Order
1. `python3 scripts/run_collectors.py` (Clock A Ecosystem Radar + Clock B Per-Company Watchdog)
2. **Seat 1:** `skills/01-librarian-triage.md` → resolves entities, updates `graph/nodes.json` & `edges.json`, tags `NEW_STARTUP` vs. `COMPANY_DELTA` vs. `THESIS_SHIFT`.
3. **Seat 2 (6 Parallel Desks):** `skills/02-sector-desks.md` → updates `graph/theses.json` and proposes candidate promotions per sector (`Desk A`..`Desk F`).
4. **Seat 3:** `skills/03-deal-principal.md` → performs targeted founder/traction/contact/warm-path lookups on today's top 1–3 Tier-1 promotions.
5. **Seat 4:** `skills/04-managing-editor.md` → writes `briefs/YYYY-MM-DD-daily-sheet.md` (Teach-First, Zero Jargon, Claimed vs. Verified, 2-Part Default + Earned Scout Cards).
6. **Seat 5 (Isolated Process):** `skills/05-blind-verifier.md` → audits the Daily Sheet strictly against raw `staging/` + `config/thesis.json`, stamps `PASS` or `FLAG` in `state/verifier_latest.json` and `state/runs.json`. If `FLAG`, Seat 4 must fix/demote before `scripts/generate_brief.py` updates `viewer.html`.
