#!/usr/bin/env python3
"""
High growth potential AI companies: the companies the potential growth judge kept, in one file.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/high_growth_potential_ai_companies.py" [--out DIR]

Checks that every company in confirmed_ai_companies.csv has a complete judge file in
part3_growth/15_potential_growth_judge/{SYMBOL}_potential_growth_judge.md.
A judge file is complete if it starts with "# SYMBOL:" and
has a Decision line (keep or drop) and a Reason line with text.
If any check fails, it lists every problem and writes nothing. Otherwise it writes, in industry order:
    high_growth_potential_ai_companies.csv   at the top of the output folder: the kept companies, with the
                                             columns of confirmed_ai_companies.csv
    potential_growth_judged_all.md           in part3_growth/16_high_growth_potential_ai_companies/: every
                                             company's judgment, for reference
Makes no API calls.

Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
FIELDS = ["Decision", "Reason"]


def judgment(symbol, path):
    """(fields, problems) for the judge file at path; an empty problems list means it is complete."""
    if not os.path.exists(path):
        return {}, ["no judge file"]
    text = open(path, encoding="utf-8").read().strip()
    problems, fields = [], {}
    if not text.startswith(f"# {symbol}:"):
        problems.append(f"first line is not '# {symbol}: Company Name'")
    for name in FIELDS:
        m = re.search(rf"^{name}:[ \t]*(.*)$", text, re.M)
        fields[name] = m.group(1).strip() if m else ""
        if not m:
            problems.append(f"no {name} line")
        elif not fields[name]:
            problems.append(f"empty {name} line")
    if fields["Decision"] and fields["Decision"] not in ("keep", "drop"):
        problems.append(f"Decision is '{fields['Decision']}', not keep or drop")
    fields["text"] = text
    return fields, problems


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
    step_dir = os.path.join(growth_dir, "16_high_growth_potential_ai_companies")
    confirmed_path = os.path.join(out_dir, "confirmed_ai_companies.csv")
    if not os.path.exists(confirmed_path):
        print("No confirmed_ai_companies.csv in the output folder.")
        sys.exit(1)
    with open(confirmed_path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        columns = reader.fieldnames
        rows = sorted(reader, key=lambda r: (r["industry"], r["company_name"]))
    failed, judged = [], []
    for row in rows:
        symbol = row["symbol"]
        path = os.path.join(growth_dir, "15_potential_growth_judge", f"{symbol}_potential_growth_judge.md")
        fields, problems = judgment(symbol, path)
        if problems:
            failed.append(f"{symbol}: {'; '.join(problems)}")
        else:
            judged.append((row, fields))
    if failed:
        print(f"{len(failed)} of {len(rows)} companies have problems. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    kept = [row for row, fields in judged if fields["Decision"] == "keep"]
    with open(os.path.join(out_dir, "high_growth_potential_ai_companies.csv"), "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        writer.writerows(kept)
    os.makedirs(step_dir, exist_ok=True)
    with open(os.path.join(step_dir, "potential_growth_judged_all.md"), "w", encoding="utf-8") as fh:
        fh.write("\n\n".join(fields["text"] for _, fields in judged) + "\n")
    print(f"{len(judged)} judged: {len(kept)} kept, {len(judged) - len(kept)} dropped.")


if __name__ == "__main__":
    main()
