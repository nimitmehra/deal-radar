# Seat 5 — Blind Adversarial Auditor (`05-blind-verifier.md`)

**Scratch Folder:** `staging/scratch/05_blind_verifier/`  
**Allowed Inputs ONLY:** `briefs/YYYY-MM-DD-daily-sheet.md`, raw `staging/*.json`, `config/thesis.json`, `graph/nodes.json`  
**Forbidden Inputs:** `staging/scratch/01_*` through `04_*` (must remain 100% blind to writer/principal reasoning)  
**Outputs:** `state/verifier_latest.json` and append to `state/runs.json` (`PASS` or `FLAG`)

## Four Adversarial Kill Tests (Run on Every Claim in the Daily Sheet)
1. **AUDIT-01 — Source & Traction Fidelity:** Open/check the raw `staging/` record for every named company, founder, metric, and URL. Did the writer exaggerate an unpaid trial, LOI, or grant application into "paid contract / revenue"? Did any unverified number or fake email slip in?
2. **AUDIT-02 — Wrapper & Chinese-Kit Smell Test:** For Enterprise Tier-1 picks, is there real systems/data/governance depth or is it a thin prompt wrapper? For Physical/Defense Tier-1 picks, does it address BOM/physics reality or assemble off-the-shelf kits?
3. **AUDIT-03 — Portfolio Conflict & Stage Window Check:** Cross-check every Section 1 company against `config/thesis.json -> portfolio_conflicts` (and optional local `config/local.json`). Zero conflicted or late-stage Series C+ companies may sit in Section 1.
4. **AUDIT-04 — 50/50 Quota & Jargon Check:** Verify Section 1 and Section 3 both include Enterprise AI/DB/Cyber AND Physical Deep Tech/Defense/Industrials, and flag any unexplained jargon that violates the plain-English rule.

## Verdict Rule
- If **all 4 tests pass** with zero factual/conflict errors → emit `"verdict": "PASS"`.
- If **any factual error, conflict leak, unsourced claim, or missing 50/50 balance** is found → emit `"verdict": "FLAG"` with exact line-level `hard_failures` so Seat 4 fixes or demotes the offending card before publication.
