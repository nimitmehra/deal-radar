# Deal Radar v2.0 — 50/50 Venture Intelligence & Sourcing Harness

An open-source **7-seat multi-agent VC sourcing harness**, persistent dual-memory knowledge graph (`theses.json` + `nodes.json`), per-company live website Watchdog, and **2-stage Blind Adversarial Verifier** tracking **Enterprise AI, Databases & Cyber (50%)** and **Physical Deep Tech, Defense, Space, Robotics & Industrials (50%)**.

> **Design Principle:** **Python does everything with an exact answer** (fetching APIs/RSS/YouTube/GitHub `<6mo` star velocity, diffing live websites, deduplicating entities, and checking portfolio conflicts). **Isolated AI agents do everything requiring judgment** (synthesizing frontier shifts, separating real builders from wrappers, writing plain-English scout cards, and running blind adversarial audits).

---

## High-Level Design (HLD) Visual Architecture

![Deal Radar v2.0 Vertical 5-Step Flow](docs/hld.svg)

- **Plain-English Linear HLD Walkthrough:** [`docs/hld.html`](docs/hld.html)
- **Full Technical Specification:** [`ARCHITECTURE.md`](ARCHITECTURE.md)
- **Sample Blind-Verified Everyday Action Sheet (Public Sources):** [`briefs/sample-daily-sheet.md`](briefs/sample-daily-sheet.md) · [`viewer.html`](viewer.html)

---

## Bring Your Own Login & Subscription (Prerequisites)

This repository ships **zero private data, zero API keys, and zero authenticated Bookface dumps** (`staging/*.json`, `graph/snapshots/*.json`, and `config/local.json` are gitignored by default). To run the full harness locally:

1. **Python 3.10+ (Zero External `pip` Dependencies):**
   - Works out of the box on public sources: `<6mo` GitHub Star Velocity, Hacker News, Hugging Face Trending Models, arXiv, YouTube builder channels (`@RuntimeBRT`, `Circuit Digest`, `GPU MODE`, `AI Engineer`), 8 balanced trade RSS feeds, and Clock B live website Watchdog.
2. **Optional — Connect Your Own YC Bookface Login (`yc` CLI):**
   - If you are a YC founder or investor with Bookface access, install the official `yc` CLI and authenticate **your own account** (`yc auth login`), or point `YC_CLI_BIN` to your local binary.
   - If `yc` is not installed, `scripts/gather_yc.py` skips cleanly and the rest of the harness runs normally on public sources.
3. **Bring Your Own AI Coding Agent Subscription (For the 7-Seat Agent Team):**
   - Install and authenticate your own **Claude Code** (`claude`) or **OpenAI Codex** (`codex`) subscription CLI.
   - Run `./runners/run_daily_harness.sh --agent claude` (or `--agent codex`) to execute Seats 1–4 and the isolated Seat 5 Blind Adversarial Verifier on your own credentials.
4. **Customize Your Fund Conflicts & Warm Network (`config/local.json`):**
   - Copy `config/local.example.json` to `config/local.json` (gitignored) to add your own active portfolio conflict watchlist and personal warm-intro network anchors.

---

## Start Here: Onboarding Guide for Any New Agent or System

Any incoming coding agent (`Claude Code`, `Codex`, `Antigravity`) or engineer should read these **5 files in order**:

1. **`CLAUDE.md` / `AGENTS.md`** — Non-negotiable zero-hallucination, conflict-hygiene, and blind-verifier rules.
2. **`ARCHITECTURE.md`** — Full HLD + LLD schema, 6 balanced sectors, 3-tier node funnel, and verifier kill tests.
3. **`config/thesis.json`** — 50/50 6-sector taxonomy and example conflict rules (overridden locally by `config/local.json`).
4. **`config/sources.json`** — Live Clock A collector query packs and Clock B Watchdog config.
5. **`skills/00-orchestrator.md`** — Step-by-step handoff contract for Seats 1–5 (`01-librarian-triage.md` → `05-blind-verifier.md`).

### Strict Blind-Verifier Isolation Rule
- Seats 1–4 write intermediate reasoning ONLY inside `staging/scratch/01_*` through `04_*`.
- **Seat 5 (`skills/05-blind-verifier.md`) runs in an isolated context** seeing ONLY the drafted Daily Action Sheet, raw `staging/*.json`, and `config/thesis.json`. Every fact, number, founder bio, and URL must trace back to raw `staging/` or the run receives `FLAG`.

---

## Balanced 50/50 Six-Sector Coverage

| Pillar (Quota) | Desk | Sector | Primary Leading Signals |
|---|---|---|---|
| **Enterprise AI & Software (50%)** | **Desk A** | Models, Post-Training & RL Data Layer | Hugging Face trending weights, `arXiv`, `r/LocalLLaMA`, RL-data hiring demand |
| **Enterprise AI & Software (50%)** | **Desk B** | Databases, Storage, Kernels & Compute | `Hacker News`, `GPU MODE`, `PGConf`/`OSDI`, `<6mo` GitHub Star Velocity (`stars/wk`) |
| **Enterprise AI & Software (50%)** | **Desk C** | Enterprise Agents, DevTools & Cyber | Optional BYO `Bookface` + public `Launch YC`, `r/netsec`, security papers, `/subprocessors` |
| **Physical Deep Tech & Defense (50%)** | **Desk D** | Defense, EW & Battlefield Autonomy | Battlefield teardowns, `iDEX/ADITI`, Pentagon/DIU, `Breaking Defense`, `DefenseScoop` |
| **Physical Deep Tech & Defense (50%)** | **Desk E** | Space, Aero & Specialty/Chip Materials | `IN-SPACe`, `SmallSat`, `SpaceNews`, `@RuntimeBRT`, campus lab spinouts |
| **Physical Deep Tech & Defense (50%)** | **Desk F** | Robotics, Industrial Machinery & Motors | `Circuit Digest` factory tours, `@RuntimeBRT`, `IMTEX`, `electronica India`, `The Robot Report` |

---

## Quick Start

```bash
# 1. Optional: copy personal conflict & warm-network template (gitignored)
cp config/local.example.json config/local.json

# 2. Run deterministic Clock A + Clock B collectors & Stage-1 guard (zero pip installs)
./runners/run_daily_harness.sh --agent collect-only

# 3. Run full 7-seat agentic harness + isolated Blind Verifier (BYO subscription)
./runners/run_daily_harness.sh --agent claude
# or:
./runners/run_daily_harness.sh --agent codex

# 4. Open the 4-view interactive dashboard & Everyday Action Sheet
open viewer.html
```
