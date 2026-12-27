#!/usr/bin/env python3
"""Run all deterministic Clock A & Clock B collectors before the 7-seat agent team runs."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"

COLLECTORS = [
    ("Clock A — YC Bookface (50/50 6-Sector Sweep)", "gather_yc.py"),
    ("Clock A — Sovereign Grants & Catalysts", "gather_grants.py"),
    ("Clock A — GitHub Velocity, HN, Reddit, HF Models, arXiv & YouTube", "gather_builders.py"),
    ("Clock A — Balanced Early Press RSS", "gather_coverage.py"),
    ("Clock B — Per-Company Live Surface Watchdog", "gather_watchdog.py"),
]


def main() -> None:
    for label, script in COLLECTORS:
        print(f"--> {label} ({script})")
        proc = subprocess.run([sys.executable, str(SCRIPTS / script)], cwd=str(ROOT))
        if proc.returncode != 0:
            print(f"[WARN] {script} exited with code {proc.returncode}")


if __name__ == "__main__":
    main()
