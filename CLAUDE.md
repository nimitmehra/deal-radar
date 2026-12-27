# Deal Radar — Agent Rules (`CLAUDE.md` / `AGENTS.md`)

1. **Read `ARCHITECTURE.md` and `config/thesis.json` first** before modifying collectors, scoring, or brief generation.
2. **Zero hallucinations:** Never invent a funding round, valuation, customer, or email. Every company node in `graph/nodes.json` must carry at least one verified primary source URL (`bookface`, `github`, `hn`, `arxiv`, official site, or verified press RSS).
3. **Never hide conflicts:** If a startup overlaps an active portfolio company listed in `config/thesis.json` (or local `config/local.json`), tag `conflict_with` explicitly and demote it from Tier-1 Outreach while keeping it visible in the Knowledge Graph.
4. **Verifier runs last and cannot be bypassed:** Always run `python3 scripts/verify_run.py` after `build_graph.py` and record the `PASS` or `FLAG` verdict in `state/runs.json`.
5. **Keep output concise and MECE:** Plain English, crisp bullets, explicit *Bull Case* and *What Could Break* on every surfaced startup.
