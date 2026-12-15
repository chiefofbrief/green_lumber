#!/usr/bin/env python3
"""
AI Role: collect the reads.

Usage (from the repository root):
    python3 "AI Watchlist/Watchlist 2.0/ai_role_collect.py" [--out DIR]

Checks that every company in candidates.csv has a complete read in ai_role_reads/{SYMBOL}_ai_role_read.md:
the file exists, starts with "# SYMBOL:", and has the three section headings in order, each with text under it.
If any read fails, it lists every problem and writes nothing. Otherwise it writes, in industry order
(the order of the AI Role read batches):
    ai_role_reads.md          every read, for reference
    ai_role_judge_batches.md  the companies in batches of JUDGE_BATCH_SIZE, one line per batch
Makes no API calls.

Default output folder: AI Watchlist/Watchlist 2.0/output.
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SECTIONS = ["What it does in AI today", "Its other businesses", "What it is well positioned to do in AI"]
JUDGE_BATCH_SIZE = 30   # companies per judge session


def problems(symbol, path):
    """What is wrong with the read at path; an empty list means it is complete."""
    if not os.path.exists(path):
        return ["no read file"]
    text = open(path, encoding="utf-8").read().strip()
    found = []
    if not text.startswith(f"# {symbol}:"):
        found.append(f"first line is not '# {symbol}: Company Name'")
    headings = re.findall(r"^## (.+?)\s*$", text, re.M)
    if headings != SECTIONS:
        found.append(f"sections are {headings or 'none'}, expected {SECTIONS}")
    else:
        bodies = re.split(r"^## .+$", text, flags=re.M)[1:]
        found += [f"no text under {name}" for name, body in zip(SECTIONS, bodies) if not body.strip()]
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
    candidates_path = os.path.join(out_dir, "candidates.csv")
    if not os.path.exists(candidates_path):
        print("No candidates.csv in the output folder.")
        sys.exit(1)
    with open(candidates_path, encoding="utf-8", newline="") as fh:
        rows = sorted(csv.DictReader(fh), key=lambda r: (r["industry"], r["company_name"]))
    failed, reads = [], []
    for row in rows:
        path = os.path.join(out_dir, "ai_role_reads", f"{row['symbol']}_ai_role_read.md")
        found = problems(row["symbol"], path)
        if found:
            failed.append(f"{row['symbol']}: {'; '.join(found)}")
        else:
            reads.append(open(path, encoding="utf-8").read().strip())
    if failed:
        print(f"{len(failed)} of {len(rows)} reads are incomplete. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    with open(os.path.join(out_dir, "ai_role_reads.md"), "w", encoding="utf-8") as fh:
        fh.write("\n\n".join(reads) + "\n")
    symbols = [row["symbol"] for row in rows]
    lines = [f"Batch {n // JUDGE_BATCH_SIZE + 1}: {', '.join(symbols[n:n + JUDGE_BATCH_SIZE])}"
             for n in range(0, len(symbols), JUDGE_BATCH_SIZE)]
    with open(os.path.join(out_dir, "ai_role_judge_batches.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"{len(rows)} reads collected in ai_role_reads.md; {len(lines)} batches in ai_role_judge_batches.md.")


if __name__ == "__main__":
    main()
