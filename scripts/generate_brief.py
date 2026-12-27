#!/usr/bin/env python3
"""
Deal Radar v2.0 — Bundle & Printable Daily Action Sheet HTML Generator
Packages graph/nodes.json, edges.json, theses.json, verifier_latest.json, watchdog_deltas.json,
live builder/press staging feeds, and the verified Everyday Action Sheet into:
  1. briefs/YYYY-MM-DD-daily-sheet.html (clean Google-styled printable single-column sheet)
  2. graph/bundle.js (self-contained bundle for 4-view viewer.html)
"""

import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRAPH_DIR = ROOT / "graph"
STAGING = ROOT / "staging"
STATE_DIR = ROOT / "state"
BRIEFS_DIR = ROOT / "briefs"


def load_json(path: Path, default):
    return json.loads(path.read_text()) if path.exists() else default


def esc(s: str) -> str:
    return html.escape(str(s or ""))


def md_inline(text: str) -> str:
    s = esc(text)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^\)]+)\)", r'<a href="\2" target="_blank">\1</a>', s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def simple_md_to_html(md_text: str) -> str:
    out = []
    in_ul = False
    for raw_line in md_text.splitlines():
        line = raw_line.strip()
        if not line:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            continue
        if line == "---":
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append("<hr/>")
        elif line.startswith("# "):
            out.append(f"<h1>{md_inline(line[2:])}</h1>")
        elif line.startswith("## "):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append(f"<h2>{md_inline(line[3:])}</h2>")
        elif line.startswith("### "):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append(f"<h3>{md_inline(line[4:])}</h3>")
        elif line.startswith("- ") or re.match(r"^\d+\.\s+", line):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            clean = re.sub(r"^-\s+|^\d+\.\s+", "", line)
            out.append(f"<li>{md_inline(clean)}</li>")
        else:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append(f"<p>{md_inline(line)}</p>")
    if in_ul:
        out.append("</ul>")
    return "\n".join(out)


def main() -> None:
    nodes = load_json(GRAPH_DIR / "nodes.json", [])
    edges = load_json(GRAPH_DIR / "edges.json", [])
    meta = load_json(GRAPH_DIR / "meta.json", {})
    theses = load_json(GRAPH_DIR / "theses.json", {"theses": []})
    verifier = load_json(STATE_DIR / "verifier_latest.json", {"verdict": "PENDING", "checks": []})
    desk_c = load_json(STAGING / "desk_c_builders.json", {})
    desk_d = load_json(STAGING / "desk_d_coverage.json", {"articles": []})
    watchdog = load_json(STAGING / "watchdog_deltas.json", {"deltas": []})

    run_date = meta.get("run_date", datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    sheet_md_path = BRIEFS_DIR / f"{run_date}-daily-sheet.md"
    if not sheet_md_path.exists():
        sheet_md_path = BRIEFS_DIR / "sample-daily-sheet.md"
    sheet_md = sheet_md_path.read_text() if sheet_md_path.exists() else "# Daily Action Sheet Pending\n"
    sheet_body_html = simple_md_to_html(sheet_md)

    verdict = verifier.get("verdict", "PENDING")
    badge_cls = "green" if verdict == "PASS" else "amber"

    printable_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Deal Radar — Everyday Action Sheet ({esc(run_date)})</title>
<style>
  body {{ font-family: "Google Sans", -apple-system, BlinkMacSystemFont, "Inter", Arial, sans-serif; color: #202124; background: #fff; margin: 0; line-height: 1.62; font-size: 15px; }}
  main {{ max-width: 780px; margin: 0 auto; padding: 36px 26px 68px; }}
  .topbar {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }}
  .kicker {{ font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.9px; color: #1a73e8; }}
  .pill {{ font-size: 11.5px; font-weight: 700; padding: 3px 10px; border-radius: 999px; border: 1px solid; }}
  .pill.green {{ background: #e6f4ea; color: #137333; border-color: #b7dfc4; }}
  .pill.amber {{ background: #fef7e0; color: #b06000; border-color: #f6dc8d; }}
  h1 {{ font-size: 22px; margin: 0 0 8px; }}
  h2 {{ font-size: 16.5px; margin: 28px 0 12px; padding-bottom: 6px; border-bottom: 1px solid #dadce0; color: #1a73e8; }}
  h3 {{ font-size: 15.5px; margin: 22px 0 6px; color: #202124; }}
  p {{ margin: 0 0 10px; }}
  ul {{ margin: 6px 0 14px; padding-left: 20px; }}
  li {{ margin-bottom: 6px; }}
  a {{ color: #1a73e8; text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  code {{ background: #f8f9fa; padding: 1px 5px; border-radius: 4px; font-size: 0.9em; }}
  hr {{ border: none; border-top: 1px solid #dadce0; margin: 18px 0; }}
</style>
</head>
<body><main>
  <div class="topbar">
    <div class="kicker">Deal Radar v2.0 · 7-Seat Venture Intelligence Harness</div>
    <span class="pill {badge_cls}">BLIND VERIFIER: {esc(verdict)}</span>
  </div>
  {sheet_body_html}
</main></body></html>"""

    BRIEFS_DIR.mkdir(parents=True, exist_ok=True)
    (BRIEFS_DIR / f"{run_date}-daily-sheet.html").write_text(printable_html)

    bundle = {
        "meta": meta,
        "verifier": verifier,
        "theses": theses.get("theses", []),
        "nodes": nodes,
        "edges": edges,
        "daily_sheet_html": sheet_body_html,
        "daily_sheet_md": sheet_md,
        "github_repos": desk_c.get("github_repos", [])[:20],
        "hn_stories": desk_c.get("hn_stories", [])[:15],
        "hf_models": desk_c.get("hf_models", [])[:12],
        "arxiv_papers": desk_c.get("arxiv_papers", [])[:15],
        "youtube_videos": desk_c.get("youtube_videos", [])[:16],
        "rss_articles": desk_d.get("articles", [])[:35],
        "watchdog_deltas": watchdog.get("deltas", []),
    }
    (GRAPH_DIR / "bundle.js").write_text(
        "// Auto-generated by scripts/generate_brief.py (Deal Radar v2.0)\n"
        "window.DEAL_RADAR_DATA = " + json.dumps(bundle) + ";\n"
    )
    print(f"[Brief & Bundle v2] Wrote briefs/{run_date}-daily-sheet.html and graph/bundle.js.")


if __name__ == "__main__":
    main()
