#!/usr/bin/env python3
"""
Update the tracking columns in the AI watchlist summary table, and list the companies
that need new reads.

Usage (from the repository root, with FMP_API_KEY set):
    python3 "scripts/screener scripts/update_watchlist_tracking.py"

The only input is each company's Last update date in the summary table of
`data/screener/AI Watchlist.md`: the date its reads were last written. For every company it fetches from FMP
(https://financialmodelingprep.com/stable/):
    historical-price-eod/light -> the close on the Last update date (or the last close before it)
    quote                      -> the latest price
    earnings                   -> past and upcoming report dates

It rewrites two columns, Change since update and Next earnings, and the "Tracking columns
updated" date, then prints the companies that need new reads:
    - earnings reported since the Last update date
    - price moved more than PRICE_THRESHOLD since the Last update date
Nothing else in the file is changed, and nothing is stored between runs.
"""

import json
import os
import sys
import time
import urllib.request
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
FILE = os.path.join(REPO, "data", "screener", "AI Watchlist.md")
BASE = "https://financialmodelingprep.com/stable"
KEY = os.environ.get("FMP_API_KEY")
PRICE_THRESHOLD = 15.0  # percent, either direction
STAMP = "Tracking columns updated: "


def get(endpoint, params):
    url = f"{BASE}/{endpoint}?{params}&apikey={KEY}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                return json.load(r)
        except Exception:
            time.sleep(1 + attempt)
    return None


def close_on(symbol, day):
    start = (date.fromisoformat(day) - timedelta(days=10)).isoformat()
    rows = get("historical-price-eod/light", f"symbol={symbol}&from={start}&to={day}") or []
    rows = [r for r in rows if r.get("date") and r["date"] <= day and r.get("price")]
    return max(rows, key=lambda r: r["date"])["price"] if rows else None


def main():
    if not KEY:
        sys.exit("FMP_API_KEY is not set")
    lines = open(FILE, encoding="utf-8").read().split("\n")
    hi = next(i for i, l in enumerate(lines) if l.startswith("| Symbol |"))
    head = [x.strip() for x in lines[hi].strip().strip("|").split("|")]
    ix = {name: head.index(name) for name in head}
    rows, j = [], hi + 2
    while j < len(lines) and lines[j].startswith("| "):
        rows.append([x.strip() for x in lines[j].strip().strip("|").split("|")])
        j += 1
    today = date.today().isoformat()
    actions = []

    for n, r in enumerate(rows, 1):
        s, updated = r[ix["Symbol"]], r[ix["Last update"]]
        reasons = []
        base = close_on(s, updated)
        q = get("quote", f"symbol={s}") or [{}]
        price = (q[0] if q else {}).get("price")
        if price and base:
            change = (price / base - 1) * 100
            r[ix["Change since update"]] = f"{change:+.1f}%"
            if abs(change) > PRICE_THRESHOLD:
                reasons.append(f"price {change:+.1f}% since last update")
        else:
            r[ix["Change since update"]] = "-"
        dates = sorted(x["date"] for x in (get("earnings", f"symbol={s}&limit=10") or []) if x.get("date"))
        upcoming = [d for d in dates if d >= today]
        r[ix["Next earnings"]] = upcoming[0] if upcoming else "-"
        reported = [d for d in dates if updated < d < today]
        if reported:
            reasons.append(f"earnings {reported[-1]} since last update")
        if reasons:
            actions.append(f"  {s}  " + ", ".join(reasons) + f" (last update {updated})")
        print(f"[{n}/{len(rows)}] {s}", flush=True)
        time.sleep(0.1)

    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(r) + " |" for r in rows]
    lines = lines[:hi] + out + lines[j:]
    k = next((i for i, l in enumerate(lines) if l.startswith(STAMP)), None)
    if k is not None:
        lines[k] = STAMP + today
    open(FILE, "w", encoding="utf-8").write("\n".join(lines))

    print(f"\nTable updated ({len(rows)} companies), {STAMP}{today}")
    print(f"Needs new reads ({len(actions)}):" if actions else "No company needs new reads.")
    print("\n".join(actions))


if __name__ == "__main__":
    main()
