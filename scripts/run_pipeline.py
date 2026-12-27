#!/usr/bin/env python3
"""
Master Pipeline Orchestrator (/deal-radar)
Runs Desks A–E -> Knowledge Graph Builder -> Adversarial Blind Verifier -> Brief & Viewer Bundle.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"

STEPS = [
    ("Desk A — YC Bookface Live Collector", "gather_yc.py"),
    ("Desk B & E — Sovereign Grants & Catalysts", "gather_grants.py"),
    ("Desk C — GitHub / HN / arXiv Live Builders", "gather_builders.py"),
    ("Desk D — Live Defense & AI Press RSS", "gather_coverage.py"),
    ("Knowledge Graph & Signal Stacking", "build_graph.py"),
    ("Adversarial Blind Verifier", "verify_run.py"),
    ("MECE Brief & Interactive Viewer Bundle", "generate_brief.py"),
]


def main() -> None:
    print("=== Deal Radar Pipeline Run ===\n")
    for label, script in STEPS:
        print(f"--> Running {label} ({script})...")
        proc = subprocess.run([sys.executable, str(SCRIPTS / script)], cwd=str(ROOT))
        if proc.returncode != 0:
            print(f"[ERROR] {script} exited with code {proc.returncode}")
            sys.exit(proc.returncode)
    print("\n=== Pipeline Complete. Open viewer.html or briefs/ to inspect results. ===")


if __name__ == "__main__":
    main()
