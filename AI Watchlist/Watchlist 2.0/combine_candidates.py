#!/usr/bin/env python3
"""
Combine candidates: every company kept in any picks_{subsector}.md file, in one file.

Usage (from the repository root):
    python3 "AI Watchlist/Watchlist 2.0/combine_candidates.py" [--out DIR]

Reads staged.csv and the 12 picks_{subsector}.md files from DIR. Checks the picks files first and stops if:
  - any of the 12 is missing;
  - a line is not SYMBOL:reason;
  - a symbol was not staged for that sub-sector;
  - a symbol appears twice in one file.

Output, in DIR:
  candidates.csv   one row per kept company: symbol, company_name, industry, description, the sub-sectors
                   that kept it, and the reasons, each labelled with its sub-sector
Prints the number of candidates and the number kept per sub-sector. Default folder: output/ next to this script.
"""
import csv
import os
import sys

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
SUBSECTORS = ["networking", "power", "electrical", "wafers", "cooling", "data",
              "trust", "runtime", "processors", "racks", "memory", "tools"]
COLS = ["symbol", "company_name", "industry", "description"]


def main():
    args = sys.argv[1:]
    out_dir = args[args.index("--out") + 1] if "--out" in args else OUT_DIR

    with open(os.path.join(out_dir, "staged.csv"), encoding="utf-8", newline="") as fh:
        staged = {row["symbol"]: row for row in csv.DictReader(fh)}
    staged_in = {sym: set(s.strip() for s in row["subsectors"].split(",")) for sym, row in staged.items()}

    missing = [s for s in SUBSECTORS if not os.path.exists(os.path.join(out_dir, f"picks_{s}.md"))]
    if missing:
        sys.exit("Missing picks files: " + ", ".join(f"picks_{s}.md" for s in missing))

    errors, kept, counts = [], {}, {}
    for sub in SUBSECTORS:
        seen = set()
        with open(os.path.join(out_dir, f"picks_{sub}.md"), encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                sym, sep, reason = line.partition(":")
                sym, reason = sym.strip(), reason.strip()
                where = f"picks_{sub}.md line {n}"
                if not sep or not sym or not reason or " " in sym:
                    errors.append(f"{where}: not SYMBOL:reason")
                    continue
                if sub not in staged_in.get(sym, set()):
                    errors.append(f"{where}: {sym} was not staged for {sub}")
                    continue
                if sym in seen:
                    errors.append(f"{where}: {sym} appears twice")
                    continue
                seen.add(sym)
                kept.setdefault(sym, []).append((sub, reason))
        counts[sub] = len(seen)
    if errors:
        sys.exit("\n".join(errors))

    with open(os.path.join(out_dir, "candidates.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(COLS + ["subsectors", "reasons"])
        for sym, row in staged.items():
            if sym in kept:
                subs = kept[sym]
                w.writerow([row[c] for c in COLS] + [", ".join(s for s, _ in subs),
                                                     " | ".join(f"{s}: {r}" for s, r in subs)])

    print(f"Candidates: {len(kept)} of {len(staged)} staged companies")
    for sub in SUBSECTORS:
        print(f"  {sub}: {counts[sub]}")


if __name__ == "__main__":
    main()
