#!/usr/bin/env python3
"""
Clock A — Live Technical Frontier & Builder Signals Collector (50/50 Enterprise & Physical)
Zero external Python dependencies. Pulls live from 6 distinct frontier surfaces:
  1. GitHub Young-Repo Star Velocity (<6 months old, computed stars/week)
  2. Hacker News (Show HN + Launch YC)
  3. Technical Subreddits (r/LocalLLaMA, r/Database, r/netsec, r/CredibleDefense, r/robotics, r/PLC)
  4. Hugging Face Trending Models API (separate from papers!)
  5. arXiv Fresh Papers (cs.DB, cs.CR, VLM-drones/robots, GPS-denied/counter-UAS)
  6. YouTube Builder Channels (@RuntimeBRT, @CircuitDigest, @GPUMode, @aiDotEngineer) via native XML feed
"""

import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "config" / "sources.json"
OUT_PATH = ROOT / "staging" / "desk_c_builders.json"

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) DealRadar/2.0"


def http_get_json(url: str, timeout: int = 15):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def http_get_text(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def gather_github_velocity(queries: list[str]) -> tuple[list[dict], list[str]]:
    seen: dict[str, dict] = {}
    errors: list[str] = []
    now = datetime.now(timezone.utc)
    for q in queries:
        url = (
            "https://api.github.com/search/repositories?"
            + urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": 5})
        )
        try:
            data = http_get_json(url)
            for item in data.get("items", []):
                fn = item.get("full_name")
                if not fn or fn in seen:
                    continue
                created = item.get("created_at") or ""
                stars = item.get("stargazers_count", 0)
                age_days = 30
                try:
                    dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
                    age_days = max(1, (now - dt).days)
                except Exception:
                    pass
                stars_per_week = round(stars / (age_days / 7.0), 1)
                seen[fn] = {
                    "type": "github_repo",
                    "name": item.get("name"),
                    "full_name": fn,
                    "owner": (item.get("owner") or {}).get("login"),
                    "description": (item.get("description") or "").strip(),
                    "url": item.get("html_url"),
                    "homepage": (item.get("homepage") or "").strip(),
                    "stars": stars,
                    "forks": item.get("forks_count", 0),
                    "age_days": age_days,
                    "stars_per_week": stars_per_week,
                    "language": item.get("language") or "",
                    "topics": item.get("topics") or [],
                    "created_at": created,
                    "pushed_at": item.get("pushed_at"),
                    "matched_query": q,
                }
        except Exception as e:
            errors.append(f"GitHub '{q}': {e}")
    repos = sorted(seen.values(), key=lambda x: x.get("stars_per_week", 0), reverse=True)
    return repos, errors


def gather_hn(queries: list[str]) -> tuple[list[dict], list[str]]:
    seen: dict[str, dict] = {}
    errors: list[str] = []
    for q in queries:
        tags = "show_hn" if q.lower().startswith("show hn") else "story"
        clean_q = q.replace("Show HN ", "")
        url = (
            "https://hn.algolia.com/api/v1/search_by_date?"
            + urllib.parse.urlencode({"query": clean_q, "tags": tags, "hitsPerPage": 8})
        )
        try:
            data = http_get_json(url)
            for hit in data.get("hits", []):
                oid = hit.get("objectID")
                title = (hit.get("title") or "").strip()
                if not oid or not title or oid in seen:
                    continue
                points = hit.get("points") or 0
                if points < 5 and "launch yc" not in title.lower():
                    continue
                seen[oid] = {
                    "type": "hn_story",
                    "id": oid,
                    "title": title,
                    "author": hit.get("author") or "",
                    "points": points,
                    "num_comments": hit.get("num_comments") or 0,
                    "url": hit.get("url") or f"https://news.ycombinator.com/item?id={oid}",
                    "hn_url": f"https://news.ycombinator.com/item?id={oid}",
                    "created_at": hit.get("created_at"),
                    "matched_query": q,
                }
        except Exception as e:
            errors.append(f"HN '{q}': {e}")
    return sorted(seen.values(), key=lambda x: x.get("points", 0), reverse=True), errors


def gather_subreddits(sub_cfgs: list[dict]) -> tuple[list[dict], list[str]]:
    posts: list[dict] = []
    errors: list[str] = []
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for sc in sub_cfgs:
        sub = sc["sub"]
        # Reddit Atom RSS is reliable without OAuth
        url = f"https://www.reddit.com/r/{sub}/top/.rss?t=week&limit=6"
        try:
            raw = http_get_text(url, timeout=15)
            root = ET.fromstring(raw)
            for entry in root.findall("atom:entry", ns)[:5]:
                title = " ".join((entry.findtext("atom:title", "", ns) or "").split())
                link_el = entry.find("atom:link", ns)
                link = link_el.attrib.get("href", "") if link_el is not None else ""
                updated = (entry.findtext("atom:updated", "", ns) or "").strip()
                if not title or not link:
                    continue
                posts.append({
                    "type": "reddit_post",
                    "subreddit": f"r/{sub}",
                    "pillar": sc["pillar"],
                    "sector": sc["sector"],
                    "title": title,
                    "url": link,
                    "updated": updated,
                })
        except Exception as e:
            errors.append(f"Reddit r/{sub}: {e}")
    return posts, errors


def gather_huggingface(endpoint: str) -> tuple[list[dict], list[str]]:
    models: list[dict] = []
    errors: list[str] = []
    try:
        data = http_get_json(endpoint, timeout=15)
        for m in data[:12]:
            mid = m.get("id") or m.get("modelId")
            if not mid:
                continue
            models.append({
                "type": "hf_model",
                "id": mid,
                "url": f"https://huggingface.co/{mid}",
                "pipeline_tag": m.get("pipeline_tag") or "",
                "likes": m.get("likes", 0),
                "downloads": m.get("downloads", 0),
                "trending_score": m.get("trendingScore", 0),
                "tags": (m.get("tags") or [])[:6],
            })
    except Exception as e:
        errors.append(f"HuggingFace trending: {e}")
    return models, errors


def gather_arxiv(queries: list[str]) -> tuple[list[dict], list[str]]:
    seen: dict[str, dict] = {}
    errors: list[str] = []
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for q in queries:
        url = (
            "https://export.arxiv.org/api/query?"
            + urllib.parse.urlencode({"search_query": q, "start": 0, "max_results": 4, "sortBy": "submittedDate", "sortOrder": "descending"})
        )
        try:
            root = ET.fromstring(http_get_text(url, timeout=20))
            for entry in root.findall("atom:entry", ns):
                aid = (entry.findtext("atom:id", "", ns) or "").strip()
                title = " ".join((entry.findtext("atom:title", "", ns) or "").split())
                if not aid or not title or aid in seen:
                    continue
                seen[aid] = {
                    "type": "arxiv_paper",
                    "id": aid,
                    "title": title,
                    "authors": [(a.findtext("atom:name", "", ns) or "").strip() for a in entry.findall("atom:author", ns)][:5],
                    "summary": " ".join((entry.findtext("atom:summary", "", ns) or "").split())[:360],
                    "url": aid,
                    "published": (entry.findtext("atom:published", "", ns) or "").strip(),
                    "matched_query": q,
                }
        except Exception as e:
            errors.append(f"arXiv '{q}': {e}")
    return sorted(seen.values(), key=lambda x: x.get("published", ""), reverse=True), errors


def gather_youtube_channels(channels: list[dict]) -> tuple[list[dict], list[str]]:
    videos: list[dict] = []
    errors: list[str] = []
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for ch in channels:
        handle = ch["handle"]
        try:
            page = http_get_text(f"https://www.youtube.com/@{handle}", timeout=15)
            m = re.search(r'"externalId":"(UC[0-9A-Za-z_-]{20,})"', page) or re.search(r'channel_id=(UC[0-9A-Za-z_-]{20,})', page)
            if not m:
                errors.append(f"YouTube @{handle}: could not resolve channel_id")
                continue
            cid = m.group(1)
            feed_xml = http_get_text(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}", timeout=15)
            root = ET.fromstring(feed_xml)
            for entry in root.findall("atom:entry", ns)[:4]:
                title = " ".join((entry.findtext("atom:title", "", ns) or "").split())
                link_el = entry.find("atom:link", ns)
                link = link_el.attrib.get("href", "") if link_el is not None else ""
                pub = (entry.findtext("atom:published", "", ns) or "").strip()
                if not title or not link:
                    continue
                videos.append({
                    "type": "youtube_video",
                    "channel": ch["name"],
                    "handle": f"@{handle}",
                    "pillar": ch["pillar"],
                    "title": title,
                    "url": link,
                    "published": pub,
                })
        except Exception as e:
            errors.append(f"YouTube @{handle}: {e}")
    return sorted(videos, key=lambda x: x.get("published", ""), reverse=True), errors


def main() -> None:
    cfg = json.loads(SOURCES_PATH.read_text())["clock_a_ecosystem_radar"]
    repos, gh_err = gather_github_velocity(cfg["github_velocity_young_repos"]["queries"])
    hn_stories, hn_err = gather_hn(cfg["hacker_news"]["queries"])
    reddit_posts, rd_err = gather_subreddits(cfg["technical_subreddits"])
    hf_models, hf_err = gather_huggingface(cfg["huggingface_models"]["endpoint"])
    papers, ax_err = gather_arxiv(cfg["arxiv_queries"])
    yt_videos, yt_err = gather_youtube_channels(cfg["youtube_builder_channels"])

    out = {
        "desk": "clock_a_builders_and_frontier",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "counts": {
            "github_young_repos": len(repos),
            "hn_stories": len(hn_stories),
            "reddit_posts": len(reddit_posts),
            "hf_trending_models": len(hf_models),
            "arxiv_papers": len(papers),
            "youtube_videos": len(yt_videos),
        },
        "errors": gh_err + hn_err + rd_err + hf_err + ax_err + yt_err,
        "github_repos": repos,
        "hn_stories": hn_stories,
        "reddit_posts": reddit_posts,
        "hf_models": hf_models,
        "arxiv_papers": papers,
        "youtube_videos": yt_videos,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(out, indent=2))
    print(
        f"[Clock A — Frontier & Builders] GH(<6mo)={len(repos)}, HN={len(hn_stories)}, "
        f"Reddit={len(reddit_posts)}, HF Models={len(hf_models)}, arXiv={len(papers)}, YouTube={len(yt_videos)}."
    )


if __name__ == "__main__":
    main()
