#!/usr/bin/env bash
# Autonomous Daily Runner for Deal Radar v2.0
# Bring Your Own (BYO) Credentials:
#   - Optional Bookface CLI: install & run `yc auth login` (or set YC_CLI_BIN)
#   - Agent Subscription: install & authenticate your own `claude` (Claude Code) or `codex` (OpenAI Codex) CLI
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

AGENT="collect-only"
if [[ "${1:-}" == "--agent" && -n "${2:-}" ]]; then
  AGENT="$2"
fi

DATE_UTC="$(date -u +%Y-%m-%d)"
echo "=== Deal Radar v2.0 Run ($DATE_UTC) | Mode: $AGENT ==="

# Clean isolated scratch folders before each run (blind-agent isolation rule)
rm -rf staging/scratch
mkdir -p staging/scratch/{01_librarian,02_desks,03_principal,04_editor,05_blind_verifier}

# Step 1: Deterministic Python Collectors (Clock A Ecosystem Radar + Clock B Entity Watchdog)
python3 scripts/run_collectors.py
python3 scripts/build_graph.py
python3 scripts/verify_run.py

if [[ "$AGENT" == "claude" ]]; then
  if ! command -v claude >/dev/null 2>&1; then
    echo "[ERROR] Claude Code CLI ('claude') not found. Install & authenticate your own subscription first."
    exit 1
  fi
  echo "--> Running Seats 1–4 via your authenticated Claude Code subscription..."
  claude -p "Read CLAUDE.md and skills/00-orchestrator.md. Execute Seats 1, 2, 3, and 4 using staging/ data for $DATE_UTC. Do NOT run Seat 5."
  echo "--> Running Seat 5 (Isolated Blind Adversarial Auditor)..."
  claude -p "Read skills/05-blind-verifier.md ONLY. Audit briefs/${DATE_UTC}-daily-sheet.md strictly against raw staging/*.json and config/thesis.json. Write state/verifier_latest.json and append state/runs.json."
elif [[ "$AGENT" == "codex" ]]; then
  if ! command -v codex >/dev/null 2>&1; then
    echo "[ERROR] OpenAI Codex CLI ('codex') not found. Install & authenticate your own subscription first."
    exit 1
  fi
  echo "--> Running Seats 1–4 via your authenticated Codex subscription..."
  codex exec "Read AGENTS.md and skills/00-orchestrator.md. Execute Seats 1, 2, 3, and 4 for $DATE_UTC. Do NOT run Seat 5."
  echo "--> Running Seat 5 (Isolated Blind Adversarial Auditor)..."
  codex exec "Read skills/05-blind-verifier.md ONLY. Audit briefs/${DATE_UTC}-daily-sheet.md strictly against raw staging/*.json and config/thesis.json. Write state/verifier_latest.json and append state/runs.json."
fi

# Step 3: Rebuild deterministic bundle & HTML outputs
python3 scripts/generate_brief.py
echo "=== Run Complete. Open viewer.html to inspect results. ==="
