#!/usr/bin/env python3
"""
AI Role: run all and combine.

Usage (from the repository root):
    python3 "AI Watchlist/Watchlist 2.0/ai_role_run.py" SYMBOL=subsector,subsector [SYMBOL=...] [--out DIR]
        Runs the filings, revenue and news scripts for these companies, then combines their outputs.
    python3 "AI Watchlist/Watchlist 2.0/ai_role_run.py" --candidates [subsector,subsector] [--out DIR]
        Runs every company in candidates.csv in the output folder, using its sub-sectors column.
        With sub-sectors given, only the companies with at least one of them, e.g. --candidates power
        or --candidates data,trust,runtime,tools.
    python3 "AI Watchlist/Watchlist 2.0/ai_role_run.py" --combine-only SYMBOL [SYMBOL ...] [--out DIR]
        Only rebuilds the combined files from the outputs already in the folder.

Combined file per company, {SYMBOL}_ai_role.md: header (symbol, name, No SEC filings flag),
then Revenue breakdown, Filing passages and News, from {SYMBOL}_revenue.md, {SYMBOL}_filings.md and
{SYMBOL}_news.md. Needs the FMP_API_KEY environment variable (FMP gives the company name).
Default output folder: AI Watchlist/Watchlist 2.0/output.
"""

import csv
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
NO_FILINGS = "No SEC filings: no 10-K, 10-Q, 20-F or 40-F in the last two years."
PROFILE_URL = "https://financialmodelingprep.com/stable/profile"
SUBSECTORS = ["networking", "power", "electrical", "wafers", "cooling", "data",
              "trust", "runtime", "processors", "racks", "memory", "tools"]


def company_name(symbol, api_key):
    try:
        q = urllib.parse.urlencode({"symbol": symbol, "apikey": api_key})
        with urllib.request.urlopen(f"{PROFILE_URL}?{q}", timeout=30) as r:
            data = json.load(r)
        return (data[0].get("companyName") or "") if isinstance(data, list) and data else ""
    except Exception:
        return ""


def read(path):
    return open(path, encoding="utf-8").read().strip() if os.path.exists(path) else ""


def combine(symbol, out_dir, api_key):
    revenue = read(os.path.join(out_dir, f"{symbol}_revenue.md")) or "## Revenue breakdown\n\nNot run."
    filings = read(os.path.join(out_dir, f"{symbol}_filings.md")) or "Not run."
    news = read(os.path.join(out_dir, f"{symbol}_news.md")) or "## News\n\nNot run."
    flagged = filings.startswith(NO_FILINGS)
    if not filings.startswith("## Filing passages"):
        filings = "## Filing passages\n\n" + filings
    name = company_name(symbol, api_key)
    header = [f"# {symbol}" + (f": {name}" if name else "")]
    if flagged:
        header += ["", NO_FILINGS]
    text = "\n".join(header) + "\n\n" + "\n\n".join([revenue, filings, news]) + "\n"
    with open(os.path.join(out_dir, f"{symbol}_ai_role.md"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
        del args[i:i + 2]
    combine_only = "--combine-only" in args
    args = [a for a in args if a != "--combine-only"]
    if "--candidates" in args:
        i = args.index("--candidates")
        wanted = []
        if i + 1 < len(args) and not args[i + 1].startswith("--"):
            wanted = [s.strip().lower() for s in args[i + 1].split(",") if s.strip()]
            del args[i + 1]
        del args[i]
        unknown = [s for s in wanted if s not in SUBSECTORS]
        if unknown:
            print(f"Unknown sub-sectors: {', '.join(unknown)}")
            sys.exit(1)
        with open(os.path.join(out_dir, "candidates.csv"), encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                subs = [s.strip() for s in row["subsectors"].split(",") if s.strip()]
                if not wanted or set(subs) & set(wanted):
                    args.append(f"{row['symbol']}={','.join(subs)}")
        if not args:
            print("No candidates match.")
            sys.exit(1)
        print(f"{len(args)} companies from candidates.csv")
    if not args:
        print(__doc__)
        sys.exit(1)
    api_key = os.environ.get("FMP_API_KEY")
    if not api_key:
        print("FMP_API_KEY is not set.")
        sys.exit(1)
    companies = []
    for arg in args:
        symbol, _, subs = arg.partition("=")
        companies.append((symbol.strip().upper(), [s.strip().lower() for s in subs.split(",") if s.strip()]))
    if not combine_only:
        symbols = [s for s, _ in companies]
        for script, script_args in (("ai_role_filings.py", args), ("ai_role_revenue.py", symbols),
                                    ("ai_role_news.py", symbols)):
            print(f"== {script}")
            subprocess.run([sys.executable, os.path.join(HERE, script), *script_args, "--out", out_dir])
    os.makedirs(out_dir, exist_ok=True)
    for symbol, _ in companies:
        combine(symbol, out_dir, api_key)
        print(f"{symbol}: combined")


if __name__ == "__main__":
    main()
