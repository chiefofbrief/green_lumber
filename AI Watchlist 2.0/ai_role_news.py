#!/usr/bin/env python3
"""
AI role sources: news script.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/ai_role_news.py" SYMBOL [SYMBOL ...] [--out DIR]

For each company: fetches FMP stock news for the last 13 weeks, one request per week, keeps up to 4
AI-related articles per week (newest first), and writes {SYMBOL}_news.md: the News section.
Needs the FMP_API_KEY environment variable.

Writes to part2_confirmed_ai_companies/5_ai_role_sources/parts/ in the output folder.
Default output folder: AI Watchlist 2.0/output.
"""

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, timedelta

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
PARTS = os.path.join("part2_confirmed_ai_companies", "5_ai_role_sources", "parts")

# ---------------------------------------------------------------------------
# News
# ---------------------------------------------------------------------------

NEWS_URL = "https://financialmodelingprep.com/stable/news/stock"
NEWS_WEEKS = 13          # about 3 months, one request per 7-day window
NEWS_PER_WEEK = 4        # AI-related articles kept per week, newest first
NEWS_FETCH_LIMIT = 250   # FMP's maximum per request, so the filter sees every article in the week
NEWS_TERMS = (r"\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|generative|"
              r"\binference\b|large language|\bLLMs?\b|machine learning|\bHPC\b|high[- ]performance comput|agentic|"
              r"AI agents?|neural|model training|co-locat|large loads?")
NEWS_NAMES = ["OpenAI", "Anthropic", r"\bxAI\b", "Microsoft", "Azure", "Amazon", r"\bAWS\b", "Google", "Alphabet",
              r"\bMeta\b", "Oracle", "CoreWeave", "Nvidia", "Broadcom", r"\bAMD\b"]
# A named company's own names do not count for its own news (they appear in every article about it).
OWN_NAMES = {"GOOG": ["Google", "Alphabet"], "GOOGL": ["Google", "Alphabet"], "MSFT": ["Microsoft", "Azure"],
             "AMZN": ["Amazon", r"\bAWS\b"], "META": [r"\bMeta\b"], "ORCL": ["Oracle"], "CRWV": ["CoreWeave"],
             "NVDA": ["Nvidia"], "AVGO": ["Broadcom"], "AMD": [r"\bAMD\b"]}


def fetch_news(symbol, api_key, today=None):
    """Up to NEWS_PER_WEEK AI-related FMP articles for each of the last NEWS_WEEKS weeks, newest first.
    Returns (articles, weeks_failed)."""
    today = today or date.today()
    names = [n for n in NEWS_NAMES if n not in OWN_NAMES.get(symbol.upper(), [])]
    pattern = re.compile(NEWS_TERMS + "|" + "|".join(names), re.I)
    kept, seen, failed = [], set(), 0
    for i in range(NEWS_WEEKS):
        to_d, from_d = today - timedelta(days=7 * i), today - timedelta(days=7 * (i + 1))
        q = urllib.parse.urlencode({"symbols": symbol, "from": from_d.isoformat(), "to": to_d.isoformat(),
                                    "limit": NEWS_FETCH_LIMIT, "apikey": api_key})
        try:
            with urllib.request.urlopen(f"{NEWS_URL}?{q}", timeout=60) as r:
                week = json.load(r)
        except Exception:
            failed += 1
            continue
        n = 0
        for a in sorted(week if isinstance(week, list) else [], key=lambda a: a.get("publishedDate", ""), reverse=True):
            if n == NEWS_PER_WEEK:
                break
            if a.get("url") in seen or not pattern.search(f"{a.get('title', '')}. {a.get('text', '')}"):
                continue
            seen.add(a.get("url"))
            kept.append(a)
            n += 1
        time.sleep(0.25)
    return kept, failed


def news_markdown(articles, weeks_failed=0):
    out = [f"News: FMP, last {NEWS_WEEKS} weeks, up to {NEWS_PER_WEEK} AI-related articles per week, newest first. "
           f"{len(articles)} articles." + (f" {weeks_failed} weekly requests failed." if weeks_failed else ""), ""]
    for a in articles:
        out.append(f"### {(a.get('publishedDate') or '')[:10]} | {a.get('title', 'Untitled')}")
        out.append(f"{a.get('publisher') or a.get('site') or 'Unknown source'} | {a.get('url', '')}")
        if a.get("text"):
            out.append(a["text"].strip())
        out.append("")
    return out


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__)
        sys.exit(1)
    api_key = os.environ.get("FMP_API_KEY")
    if not api_key:
        print("FMP_API_KEY is not set.")
        sys.exit(1)
    out_dir = os.path.join(out_dir, PARTS)
    os.makedirs(out_dir, exist_ok=True)
    for symbol in (a.strip().upper() for a in args):
        articles, failed = fetch_news(symbol, api_key)
        lines = ["## News", ""] + news_markdown(articles, failed)
        with open(os.path.join(out_dir, f"{symbol}_news.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        print(f"{symbol}: {len(articles)} articles" + (f", {failed} weekly requests failed" if failed else ""))


if __name__ == "__main__":
    main()
