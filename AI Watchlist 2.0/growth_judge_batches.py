#!/usr/bin/env python3
"""
Growth judge batches: check both growth reads and batch the companies for the two growth judges.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/growth_judge_batches.py" [--out DIR]

Checks that every company in confirmed_ai_companies.csv has a complete current growth read and potential
growth read: the file exists, starts with "# SYMBOL:", and has the read's four section headings in order,
each with text under it. If any read fails, it lists every problem and writes nothing. Otherwise it writes,
in industry order, to part3_growth/13_growth_judge_batches/:
    current_growth_judge_batches.md    the companies in batches of BATCH_SIZE, for the current growth judge
    potential_growth_judge_batches.md  the same batches, for the potential growth judge
    current_growth_reads_all.md        every current growth read, for reference
    potential_growth_reads_all.md      every potential growth read, for reference
Makes no API calls.

Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
READS = {  # lens: (read folder, section headings in order)
    "current": ("11_current_growth_read",
                ["How fast sales are growing", "Growth coming in the near term",
                 "How much of the growth is AI", "Whether the growth can last"]),
    "potential": ("12_potential_growth_read",
                  ["The AI opportunity", "Ability to execute", "Impact on sales", "Timing"]),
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
    growth_dir = os.path.join(out_dir, "part3_growth")
    step_dir = os.path.join(growth_dir, "13_growth_judge_batches")
    companies_path = os.path.join(out_dir, "confirmed_ai_companies.csv")
    if not os.path.exists(companies_path):
        print("No confirmed_ai_companies.csv in the output folder.")
        sys.exit(1)
    with open(companies_path, encoding="utf-8", newline="") as fh:
        rows = sorted(csv.DictReader(fh), key=lambda r: (r["industry"], r["company_name"]))
    failed, reads = [], {lens: [] for lens in READS}
    for lens, (folder, sections) in READS.items():
        for row in rows:
            path = os.path.join(growth_dir, folder, f"{row['symbol']}_{lens}_growth_read.md")
            found = problems(row["symbol"], path, sections)
            if found:
                failed.append(f"{lens} growth read, {row['symbol']}: {'; '.join(found)}")
            else:
                reads[lens].append(open(path, encoding="utf-8").read().strip())
    if failed:
        print(f"{len(failed)} reads are incomplete. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    os.makedirs(step_dir, exist_ok=True)
    symbols = [row["symbol"] for row in rows]
    lines = [f"Batch {n // BATCH_SIZE + 1}: {', '.join(symbols[n:n + BATCH_SIZE])}"
             for n in range(0, len(symbols), BATCH_SIZE)]
    for lens in READS:
        with open(os.path.join(step_dir, f"{lens}_growth_reads_all.md"), "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(reads[lens]) + "\n")
        with open(os.path.join(step_dir, f"{lens}_growth_judge_batches.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(f"{len(rows)} companies, both reads checked; {len(lines)} batches in each judge batches file.")


if __name__ == "__main__":
    main()
