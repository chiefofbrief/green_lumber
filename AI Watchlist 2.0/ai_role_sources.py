#!/usr/bin/env python3
"""
AI role sources: gather the sources for each company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/ai_role_sources.py" SYMBOL=subsector,subsector [SYMBOL=...] [--out DIR]
        Runs the filings, revenue and news scripts for these companies, then combines their outputs.
    python3 "AI Watchlist 2.0/ai_role_sources.py" --potential [subsector,subsector] [--out DIR]
        Runs every company in potential_ai_companies.csv at the top of the output folder, using its sub-sectors column.
        With sub-sectors given, only the companies with at least one of them, e.g. --potential power
        or --potential data,trust,runtime,tools.
        With --potential, also writes ai_role_read_batches.md: every company in potential_ai_companies.csv,
        in industry order, in batches of BATCH_SIZE.
    python3 "AI Watchlist 2.0/ai_role_sources.py" --combine-only SYMBOL [SYMBOL ...] [--out DIR]
        Only rebuilds the sources files from the outputs already in the folder.

Writes to part2_confirmed_ai_companies/5_ai_role_sources/ in the output folder. Sources file per company,
{SYMBOL}_ai_role_sources.md: header (symbol, name from potential_ai_companies.csv if it is there, No SEC filings
flag), then Description (from potential_ai_companies.csv), Revenue breakdown, Filing passages and News, from
parts/{SYMBOL}_revenue.md, parts/{SYMBOL}_filings.md and parts/{SYMBOL}_news.md.
The revenue and news scripts need the FMP_API_KEY environment variable.
Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
NO_FILINGS = "No SEC filings: no 10-K, 10-Q, 20-F or 40-F in the last two years."
SUBSECTORS = ["networking", "power", "electrical", "wafers", "cooling", "data",
              "trust", "runtime", "processors", "racks", "memory", "tools"]
BATCH_SIZE = 15   # companies per AI role read session


def read(path):
    return open(path, encoding="utf-8").read().strip() if os.path.exists(path) else ""


def combine(symbol, name, description, step_dir):
    parts_dir = os.path.join(step_dir, "parts")
    description = "## Description\n\n" + (description or "Not in potential_ai_companies.csv.")
    revenue = read(os.path.join(parts_dir, f"{symbol}_revenue.md")) or "## Revenue breakdown\n\nNot run."
    filings = read(os.path.join(parts_dir, f"{symbol}_filings.md")) or "Not run."
    news = read(os.path.join(parts_dir, f"{symbol}_news.md")) or "## News\n\nNot run."
    flagged = filings.startswith(NO_FILINGS)
    if not filings.startswith("## Filing passages"):
        filings = "## Filing passages\n\n" + filings
    header = [f"# {symbol}" + (f": {name}" if name else "")]
    if flagged:
        header += ["", NO_FILINGS]
    text = "\n".join(header) + "\n\n" + "\n\n".join([description, revenue, filings, news]) + "\n"
    with open(os.path.join(step_dir, f"{symbol}_ai_role_sources.md"), "w", encoding="utf-8") as fh:
        fh.write(text)


def write_batches(rows, step_dir):
    rows = sorted(rows, key=lambda r: (r["industry"], r["company_name"]))
    symbols = [r["symbol"] for r in rows]
    lines = [f"Batch {n // BATCH_SIZE + 1}: {', '.join(symbols[n:n + BATCH_SIZE])}"
             for n in range(0, len(symbols), BATCH_SIZE)]
    with open(os.path.join(step_dir, "ai_role_read_batches.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
        del args[i:i + 2]
    combine_only = "--combine-only" in args
    args = [a for a in args if a != "--combine-only"]
    step_dir = os.path.join(out_dir, "part2_confirmed_ai_companies", "5_ai_role_sources")
    candidates_path = os.path.join(out_dir, "potential_ai_companies.csv")
    rows = []
    if os.path.exists(candidates_path):
        with open(candidates_path, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
    names = {row["symbol"]: row["company_name"] for row in rows}
    descriptions = {row["symbol"]: row["description"] for row in rows}
    if "--potential" in args:
        i = args.index("--potential")
        wanted = []
        if i + 1 < len(args) and not args[i + 1].startswith("--"):
            wanted = [s.strip().lower() for s in args[i + 1].split(",") if s.strip()]
            del args[i + 1]
        del args[i]
        unknown = [s for s in wanted if s not in SUBSECTORS]
        if unknown:
            print(f"Unknown sub-sectors: {', '.join(unknown)}")
            sys.exit(1)
        if not rows:
            print("No potential_ai_companies.csv in the output folder.")
            sys.exit(1)
        for row in rows:
            subs = [s.strip() for s in row["subsectors"].split(",") if s.strip()]
            if not wanted or set(subs) & set(wanted):
                args.append(f"{row['symbol']}={','.join(subs)}")
        if not args:
            print("No potential AI companies match.")
            sys.exit(1)
        print(f"{len(args)} companies from potential_ai_companies.csv")
        os.makedirs(step_dir, exist_ok=True)
        write_batches(rows, step_dir)
    if not args:
        print(__doc__)
        sys.exit(1)
    if not combine_only and not os.environ.get("FMP_API_KEY"):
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
    os.makedirs(step_dir, exist_ok=True)
    for symbol, _ in companies:
        combine(symbol, names.get(symbol, ""), descriptions.get(symbol, ""), step_dir)
        print(f"{symbol}: combined")


if __name__ == "__main__":
    main()
