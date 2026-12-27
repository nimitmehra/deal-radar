#!/usr/bin/env python3
"""
Clock A — Live Early Press & Trade RSS Collector (50/50 Balanced Across Tech, AI, Defense, Robotics & Space)
"""

import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "config" / "sources.json"
OUT_PATH = ROOT / "staging" / "desk_d_coverage.json"

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) DealRadar/2.0"

SIGNAL_KEYWORDS = [
    "drone", "uav", "autonomous", "counter-drone", "counter-uas", "defence", "defense",
    "idex", "drdo", "missile", "radar", "satellite", "space", "robotics", "propulsion",
    "actuator", "motor", "manufacturing", "factory", "humanoid", "cnc",
    "postgres", "database", "agent", "agentic", "llm", "inference", "kernel", "cuda",
    "semiconductor", "chip", "cybersecurity", "cyber", "guardrail",
    "seed round", "pre-seed", "raises $", "raises ₹", "funding", "y combinator",
    "accelerator", "venture capital", "peak xv", "deep tech", "deeptech", "sovereign ai",
]

STAGE_PATTERNS = [
    ("Pre-Seed", r"\bpre[-\s]?seed\b"),
    ("Seed", r"\bseed\s+(round|funding|stage|\$)\b|\braises\s+\$[1-9](\.\d)?m\b"),
    ("Accelerator", r"\by combinator\b|\baccelerator\b|\bindia ascends\b|\bantler\b|\bsurge\b"),
    ("Grant / Contract", r"\bidex\b|\baditi\b|\bsbir\b|\bdrdo\b|\bpentagon\b|\bcontract\b|\border\b"),
    ("Series A", r"\bseries\s+a\b"),
]


def strip_html(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


def fetch_feed(feed: dict) -> tuple[list[dict], str | None]:
    items: list[dict] = []
    try:
        req = urllib.request.Request(feed["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        root = ET.fromstring(raw)

        entries = root.findall(".//item")
        is_atom = False
        if not entries:
            ns = {"atom": "http://www.w3.org/2005/Atom"}
            entries = root.findall(".//atom:entry", ns)
            is_atom = True

        for el in entries[:30]:
            if is_atom:
                ns = {"atom": "http://www.w3.org/2005/Atom"}
                title = strip_html(el.findtext("atom:title", "", ns))
                link_el = el.find("atom:link", ns)
                link = (link_el.attrib.get("href") if link_el is not None else "") or ""
                pub = (el.findtext("atom:published", "", ns) or el.findtext("atom:updated", "", ns) or "").strip()
                desc = strip_html(el.findtext("atom:summary", "", ns) or el.findtext("atom:content", "", ns))
            else:
                title = strip_html(el.findtext("title", ""))
                link = (el.findtext("link", "") or "").strip()
                pub = (el.findtext("pubDate", "") or "").strip()
                desc = strip_html(el.findtext("description", ""))

            if not title or not link:
                continue
            blob = f"{title} {desc}".lower()
            matched = [kw for kw in SIGNAL_KEYWORDS if kw in blob]
            if not matched:
                continue

            stage_hint = "Coverage"
            for label, pat in STAGE_PATTERNS:
                if re.search(pat, blob):
                    stage_hint = label
                    break

            items.append({
                "source": feed["name"],
                "region": feed["region"],
                "title": title,
                "url": link,
                "published": pub,
                "summary": desc[:320],
                "matched_keywords": matched[:6],
                "stage_hint": stage_hint,
            })
        return items, None
    except Exception as e:
        return [], f"{feed['name']} ({feed['url']}): {e}"


def main() -> None:
    feeds = json.loads(SOURCES_PATH.read_text())["clock_a_ecosystem_radar"]["rss_feeds"]
    all_articles: list[dict] = []
    errors: list[str] = []
    per_feed: dict[str, int] = {}

    for f in feeds:
        items, err = fetch_feed(f)
        per_feed[f["name"]] = len(items)
        all_articles.extend(items)
        if err:
            errors.append(err)

    dedup = {a["url"]: a for a in all_articles}
    out = {
        "desk": "clock_a_press_rss",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "count": len(dedup),
        "per_feed": per_feed,
        "errors": errors,
        "articles": list(dedup.values()),
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(out, indent=2))
    print(f"[Clock A — Early Press RSS] Collected {len(dedup)} articles across {len(feeds)} balanced feeds ({len(errors)} errors).")


if __name__ == "__main__":
    main()
