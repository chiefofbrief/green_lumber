#!/usr/bin/env python3
"""
Potential AI companies: every company kept in any ai_description_picks_{subsector}.md file, in one file.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/potential_ai_companies.py" [--out DIR]

Reads, from part1_potential_ai_companies/ in the output folder, 2_keyword_match/ai_keyword_match_all.csv and the
12 3_description_pass/ai_description_picks_{subsector}.md files. Checks the picks files first and stops if:
  - any of the 12 is missing;
  - a line is not SYMBOL:reason;
  - a symbol was not matched for that sub-sector;
  - a symbol appears twice in one file.

Output, at the top of the output folder:
  potential_ai_companies.csv   one row per kept company: symbol, company_name, industry, description, and the
                               sub-sectors that kept it
Prints the number of potential AI companies and the number kept per sub-sector.
Default output folder: output/ next to this script.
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
    part_dir = os.path.join(out_dir, "part1_potential_ai_companies")
    match_path = os.path.join(part_dir, "2_keyword_match", "ai_keyword_match_all.csv")
    picks_dir = os.path.join(part_dir, "3_description_pass")

    with open(match_path, encoding="utf-8", newline="") as fh:
        staged = {row["symbol"]: row for row in csv.DictReader(fh)}
    staged_in = {sym: set(s.strip() for s in row["subsectors"].split(",")) for sym, row in staged.items()}

    missing = [s for s in SUBSECTORS if not os.path.exists(os.path.join(picks_dir, f"ai_description_picks_{s}.md"))]
    if missing:
        sys.exit("Missing picks files: " + ", ".join(f"ai_description_picks_{s}.md" for s in missing))

    errors, kept, counts = [], {}, {}
    for sub in SUBSECTORS:
        seen = set()
        with open(os.path.join(picks_dir, f"ai_description_picks_{sub}.md"), encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                sym, sep, reason = line.partition(":")
                sym, reason = sym.strip(), reason.strip()
                where = f"ai_description_picks_{sub}.md line {n}"
                if not sep or not sym or not reason or " " in sym:
                    errors.append(f"{where}: not SYMBOL:reason")
                    continue
                if sub not in staged_in.get(sym, set()):
                    errors.append(f"{where}: {sym} was not matched for {sub}")
                    continue
                if sym in seen:
                    errors.append(f"{where}: {sym} appears twice")
                    continue
                seen.add(sym)
                kept.setdefault(sym, []).append(sub)
        counts[sub] = len(seen)
    if errors:
        sys.exit("\n".join(errors))

    with open(os.path.join(out_dir, "potential_ai_companies.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(COLS + ["subsectors"])
        for sym, row in staged.items():
            if sym in kept:
                w.writerow([row[c] for c in COLS] + [", ".join(kept[sym])])

    print(f"Potential AI companies: {len(kept)} of {len(staged)} matched companies")
    for sub in SUBSECTORS:
        print(f"  {sub}: {counts[sub]}")


if __name__ == "__main__":
    main()
