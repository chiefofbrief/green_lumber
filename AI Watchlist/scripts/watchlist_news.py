#!/usr/bin/env python3
"""
News for refreshing companies on the AI watchlist. FMP only.

Usage (from the repository root, with FMP_API_KEY set):
    python3 "AI Watchlist/scripts/watchlist_news.py" SYMBOL [SYMBOL ...]

Writes AI Watchlist/scratch/{SYMBOL}_news.md: the last three months of FMP news
(one /news/stock call per 30-day window), newest first, with each article's date,
title, source, URL and text. Uses the FMP fetch from the existing news script
(scripts/stock scripts/news.py), unchanged; its Perigon functions are never imported.
"""

import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(REPO, "AI Watchlist", "scratch")
MONTHS = 3
sys.path.insert(0, os.path.join(REPO, "scripts", "stock scripts"))

from news import fetch_fmp  # noqa: E402
from shared_utils import get_date_range_months_back  # noqa: E402


def to_markdown(sym, articles, from_date, to_date):
    sources = {a.get("publisher") or a.get("site") for a in articles if (a.get("publisher") or a.get("site"))}
    md = [f"# {sym} News", f"**Fetched:** {datetime.now().strftime('%Y-%m-%d')}",
          f"**Date Range:** {from_date} to {to_date}", "**Source:** FMP", "",
          f"## Articles ({len(articles)} from {len(sources)} sources)", ""]
    for a in articles:
        d = (a.get("publishedDate") or "")[:10] or "Unknown"
        md.append(f"### {d} | {a.get('title', 'Untitled')}")
        md.append(f"**Source:** {a.get('publisher') or a.get('site') or 'Unknown'}")
        if a.get("url"):
            md.append(f"**URL:** {a['url']}")
        md.append("")
        if a.get("text"):
            md += [a["text"], ""]
        md += ["---", ""]
    return "\n".join(md)


def main():
    syms = [s.upper() for s in sys.argv[1:]]
    if not syms:
        print(__doc__)
        sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    from_date, to_date = get_date_range_months_back(MONTHS)
    for s in syms:
        articles = fetch_fmp(s, MONTHS)
        with open(os.path.join(OUT, f"{s}_news.md"), "w", encoding="utf-8") as fh:
            fh.write(to_markdown(s, articles, from_date, to_date))
        print(f"{s}: {len(articles)} articles" + ("  (none: thin coverage)" if not articles else ""))


if __name__ == "__main__":
    main()
