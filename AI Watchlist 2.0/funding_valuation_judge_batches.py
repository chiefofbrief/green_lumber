#!/usr/bin/env python3
"""
Funding and valuation judge batches: check both reads and batch the companies for the financial status and
valuation judges.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/funding_valuation_judge_batches.py" [--out DIR]

Checks that every company in high_growth_ai_companies.csv has a complete financial status read and valuation
read: the file exists, starts with "# SYMBOL:", and has the read's three section headings in order, each with
text under it. If any read fails, it lists every problem and writes nothing. Otherwise it writes, in industry
order, to part4_funding_valuation/20_funding_valuation_judge_batches/:
    financial_status_judge_batches.md  the companies in batches of BATCH_SIZE, for the financial status judge
    valuation_judge_batches.md         the same batches, for the valuation judge
    financial_status_reads_all.md      every financial status read, for reference
    valuation_reads_all.md             every valuation read, for reference
Makes no API calls.

Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
READS = {  # read: (read folder, section headings in order)
    "financial_status": ("17_financial_status_read",
                         ["How much it reinvests, and whether its own cash pays for it",
                          "How dependable that cash is",
                          "What fills the gap, and whether it could hold up in a downturn"]),
    "valuation": ("19_valuation_read",
                  ["What the price reflects", "The price against current growth",
                   "The price against potential growth"]),
}
BATCH_SIZE = 30   # companies per judge session


def problems(symbol, path, sections):
    """What is wrong with the read at path; an empty list means it is complete."""
    if not os.path.exists(path):
        return ["no read file"]
    text = open(path, encoding="utf-8").read().strip()
    found = []
    if not text.startswith(f"# {symbol}:"):
        found.append(f"first line is not '# {symbol}: Company Name'")
    headings = re.findall(r"^## (.+?)\s*$", text, re.M)
    if headings != sections:
        found.append(f"sections are {headings or 'none'}, expected {sections}")
    else:
        bodies = re.split(r"^## .+$", text, flags=re.M)[1:]
        found += [f"no text under {name}" for name, body in zip(sections, bodies) if not body.strip()]
    return found


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
        del args[i:i + 2]
    if args:
        print(__doc__)
        sys.exit(1)
    part_dir = os.path.join(out_dir, "part4_funding_valuation")
    step_dir = os.path.join(part_dir, "20_funding_valuation_judge_batches")
    companies_path = os.path.join(out_dir, "high_growth_ai_companies.csv")
    if not os.path.exists(companies_path):
        print("No high_growth_ai_companies.csv in the output folder.")
        sys.exit(1)
    with open(companies_path, encoding="utf-8", newline="") as fh:
        rows = sorted(csv.DictReader(fh), key=lambda r: (r["industry"], r["company_name"]))
    failed, reads = [], {name: [] for name in READS}
    for name, (folder, sections) in READS.items():
        for row in rows:
            path = os.path.join(part_dir, folder, f"{row['symbol']}_{name}_read.md")
            found = problems(row["symbol"], path, sections)
            if found:
                failed.append(f"{name.replace('_', ' ')} read, {row['symbol']}: {'; '.join(found)}")
            else:
                reads[name].append(open(path, encoding="utf-8").read().strip())
    if failed:
        print(f"{len(failed)} reads are incomplete. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    os.makedirs(step_dir, exist_ok=True)
    symbols = [row["symbol"] for row in rows]
    lines = [f"Batch {n // BATCH_SIZE + 1}: {', '.join(symbols[n:n + BATCH_SIZE])}"
             for n in range(0, len(symbols), BATCH_SIZE)]
    for name in READS:
        with open(os.path.join(step_dir, f"{name}_reads_all.md"), "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(reads[name]) + "\n")
        with open(os.path.join(step_dir, f"{name}_judge_batches.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(f"{len(rows)} companies, both reads checked; {len(lines)} batches in each judge batches file.")


if __name__ == "__main__":
    main()
