# Seat 1 — Graph Librarian & Triage Associate (`01-librarian-triage.md`)

**Scratch Folder:** `staging/scratch/01_librarian/`  
**Inputs:** `staging/desk_*.json`, `staging/watchdog_deltas.json`, `graph/nodes.json`, `config/thesis.json`  
**Outputs:** Updated `graph/nodes.json`, `graph/edges.json`, and `staging/scratch/01_librarian/triage_manifest.json`

## Job
1. **Canonical Entity Resolution:** Match incoming companies across Bookface, RSS articles, GitHub orgs, YouTube transcripts, and grant lists by normalized domain + legal name + founder handles. Never create duplicate nodes.
2. **Extract New Startups from Unstructured Prose & Video:** Read `staging/desk_d_coverage.json` (RSS articles) and `staging/desk_c_builders.json` (YouTube/Reddit/HN/GitHub). Extract any newly founded pre-seed/seed/accelerator startup or stealth founder spinout not yet in `graph/nodes.json`, recording its exact primary URL.
3. **Tag Event Type:** Tag every surviving signal as:
   - `THESIS_SHIFT` (frontier capability, RL-data demand, forum consensus, or battlefield shift)
   - `NEW_STARTUP` (first appearance in graph)
   - `COMPANY_DELTA` (state change on an already-tracked company from Clock B Watchdog or news)
   - `SUPPLY_CHAIN_DEAL` (B2B partnership, prime vendor win, or `/subprocessors` listing)
4. **Enforce 3-Tier Node Funnel:**
   - `Tier 3 (Silent Graph Memory)`: 1 early signal only. Store quietly in `graph/nodes.json`.
   - `Tier 2 (Radar & Movement)`: Strong pedigree single signal OR meaningful delta on a tracked startup.
   - `Tier 1 Candidate`: `>= 2` independent stacked signals + solves an active bottleneck + Pre-Seed/Seed/Accelerator window + zero `conflict_with` match.
