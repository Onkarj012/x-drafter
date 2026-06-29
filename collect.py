#!/usr/bin/env python3
"""
collect — pull candidates for the content agent. No model, no API key.

GitHub trending + Hacker News front page + your inbox.md. Prints a clean,
numbered list. The /content slash command injects this output into Claude Code,
which does all the scoring and drafting itself. This script only fetches data —
the one job better done deterministically than by the agent.

  python3 collect.py
"""

import sys
import pathlib

import requests
from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).parent
N = 14  # raw items per source


def github_trending(n=N):
    try:
        html = requests.get(
            "https://github.com/trending?since=daily",
            timeout=20, headers={"User-Agent": "Mozilla/5.0"},
        ).text
        soup = BeautifulSoup(html, "html.parser")
        out = []
        for row in soup.select("article.Box-row")[:n]:
            a = row.select_one("h2 a")
            if not a:
                continue
            name = " ".join(a.get_text().split()).replace(" / ", "/")
            desc = row.select_one("p")
            desc = desc.get_text(strip=True) if desc else ""
            star = row.select_one('a[href$="/stargazers"]')
            stars = star.get_text(strip=True) if star else ""
            out.append({"source": "github", "title": name, "desc": desc,
                        "extra": f"{stars} stars", "url": f"https://github.com/{name}"})
        return out
    except Exception as e:
        print(f"# github_trending failed: {e}", file=sys.stderr)
        return []


def hacker_news(n=N):
    try:
        ids = requests.get(
            "https://hacker-news.firebaseio.com/v0/topstories.json", timeout=20
        ).json()[:n]
        out = []
        for i in ids:
            it = requests.get(
                f"https://hacker-news.firebaseio.com/v0/item/{i}.json", timeout=20
            ).json() or {}
            out.append({"source": "hn", "title": it.get("title", ""), "desc": "",
                        "extra": f"{it.get('score', 0)} pts",
                        "url": it.get("url") or f"https://news.ycombinator.com/item?id={i}"})
        return out
    except Exception as e:
        print(f"# hacker_news failed: {e}", file=sys.stderr)
        return []


def inbox():
    out = []
    p = ROOT / "inbox.md"
    if not p.exists():
        return out
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip().lstrip("-*").strip()
        if line and not line.startswith("#"):
            out.append({"source": "inbox", "title": line, "desc": "",
                        "extra": "", "url": ""})
    return out


def main():
    items = github_trending() + hacker_news() + inbox()
    if not items:
        print("(no candidates — check network or add lines to inbox.md)")
        return
    for i, it in enumerate(items, 1):
        bits = [f"{i}. [{it['source']}] {it['title']}"]
        if it["desc"]:
            bits.append(f"— {it['desc']}")
        if it["extra"]:
            bits.append(f"({it['extra']})")
        if it["url"]:
            bits.append(it["url"])
        print(" ".join(bits))


if __name__ == "__main__":
    main()
