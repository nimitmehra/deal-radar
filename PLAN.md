# Deal Radar v2.0 — Master Execution Plan

## Phase 1 — Core Infrastructure & Dual-Clock Collectors (Built & Live)
- [x] Balanced 50/50 6-sector taxonomy & customizable portfolio conflict rules (`config/thesis.json` + optional gitignored `config/local.json`).
- [x] Multi-surface source registry (`config/sources.json`): optional BYO YC Bookface CLI, `<6mo` GitHub Star Velocity, Hacker News, 6 technical subreddits, YouTube builder channels (`@RuntimeBRT`, `Circuit Digest`, `GPU MODE`, `AI Engineer`), Hugging Face trending models, arXiv, and 8 sector RSS feeds.
- [x] **Clock A Collectors (`scripts/gather_yc.py`, `gather_builders.py`, `gather_coverage.py`, `gather_grants.py`):** Zero-dependency Python scripts writing URL-provenanced JSON to gitignored `staging/`.
- [x] **Clock B Watchdog (`scripts/gather_watchdog.py`):** Live HTTP snapshot & diff engine tracking homepage/title/hiring changes on tracked startups in gitignored `graph/snapshots/`.

## Phase 2 — 7-Seat Agent Team & Persistent Dual Memory (Built & Live)
- [x] Living Thesis & Problem Ledger (`graph/theses.json`) across all 6 sectors.
- [x] 3-Tier Node Tiering (`Tier 1 Outreach Today`, `Tier 2 Radar & Movement`, `Tier 3 Silent Memory`, `Conflict Flagged`) + append-only `timeline[]`.
- [x] Full 5-stage isolated-scratch agent skill suite (`skills/00-orchestrator.md` through `skills/05-blind-verifier.md`).
- [x] Model-agnostic autonomous runner (`runners/run_daily_harness.sh`) supporting each user's own `Claude Code` (`claude`), `Codex` (`codex`), or `collect-only` execution.
- [x] Blind Adversarial Verifier execution & audit ledger (`state/verifier_latest.json`, `state/runs.json`).

## Phase 3 — Everyday Action Sheet & 4-View Interactive Surface (Built & Live)
- [x] Plain-English **Everyday Action Sheet** (`briefs/sample-daily-sheet.md` & Google-styled `.html`).
- [x] Linear Google-styled visual HLD (`docs/hld.svg` & `docs/hld.html`).
- [x] Upgraded 4-View `viewer.html`.

## Phase 4 — Optional Plug-ins
- [ ] Paid search connector (`Exa` / `Brave` / `Grok X Search` API key in `.env`) for automated X/LinkedIn 1-hop build-in-public discovery and RL-data job-board diffs.
- [ ] Local cron / `launchd` morning scheduler + Slack/Telegram/email delivery hook.
