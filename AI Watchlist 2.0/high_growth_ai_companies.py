#!/usr/bin/env python3
"""
High growth AI companies: the companies either growth judge said yes to, in one file.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/high_growth_ai_companies.py" [--out DIR]

Checks that every company in confirmed_ai_companies.csv has a complete judge file from both growth judges,
in part3_growth/current_growth_judge/{SYMBOL}_current_growth_judge.md and
part3_growth/potential_growth_judge/{SYMBOL}_potential_growth_judge.md.
A judge file is complete if it starts with "# SYMBOL:", has a Decision line of yes, "yes, multiplying" or no,
and a Reason line with text. If any check fails, it lists every problem and writes nothing.
Otherwise it writes, in industry order:
    high_growth_ai_companies.csv   at the top of the output folder: every company either judge said yes to,
                                   with symbol, company_name, industry and subsectors from confirmed_ai_companies.csv, plus current_growth and
                                   potential_growth, each judge's Decision
    growth_judged_all.csv          in part3_growth/high_growth_ai_companies/: every company, with the same columns,
                                   for reference
    current_growth_judged_all.md   in the same folder: every current growth judgment, for reference
    potential_growth_judged_all.md in the same folder: every potential growth judgment, for reference
Makes no API calls.

Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
LENSES = ["current", "potential"]
FIELDS = ["Decision", "Reason"]
DECISIONS = ["yes", "yes, multiplying", "no"]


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
    if fields["Decision"] and fields["Decision"] not in DECISIONS:
        problems.append(f"Decision is '{fields['Decision']}', not one of {DECISIONS}")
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
    step_dir = os.path.join(growth_dir, "high_growth_ai_companies")
    confirmed_path = os.path.join(out_dir, "confirmed_ai_companies.csv")
    if not os.path.exists(confirmed_path):
        print("No confirmed_ai_companies.csv in the output folder.")
        sys.exit(1)
    with open(confirmed_path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        columns = [c for c in reader.fieldnames if c != "description"] + [f"{lens}_growth" for lens in LENSES]
        rows = sorted(reader, key=lambda r: (r["industry"], r["company_name"]))
    failed, judged = [], {lens: [] for lens in LENSES}
    for row in rows:
        symbol = row["symbol"]
        for lens in LENSES:
            path = os.path.join(growth_dir, f"{lens}_growth_judge", f"{symbol}_{lens}_growth_judge.md")
            fields, problems = judgment(symbol, path)
            if problems:
                failed.append(f"{lens} growth judge, {symbol}: {'; '.join(problems)}")
            else:
                row[f"{lens}_growth"] = fields["Decision"]
                judged[lens].append(fields["text"])
    if failed:
        print(f"{len(failed)} judge files have problems. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    kept = [row for row in rows if any(row[f"{lens}_growth"] != "no" for lens in LENSES)]
    os.makedirs(step_dir, exist_ok=True)
    for path, table in ((os.path.join(out_dir, "high_growth_ai_companies.csv"), kept),
                        (os.path.join(step_dir, "growth_judged_all.csv"), rows)):
        with open(path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(table)
    for lens in LENSES:
        with open(os.path.join(step_dir, f"{lens}_growth_judged_all.md"), "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(judged[lens]) + "\n")
    both = sum(all(row[f"{lens}_growth"] != "no" for lens in LENSES) for row in kept)
    print(f"{len(rows)} judged: {len(kept)} kept, {both} of them on both lenses.")
    for lens in LENSES:
        counts = ", ".join(f"{d} {sum(row[f'{lens}_growth'] == d for row in rows)}" for d in DECISIONS)
        print(f"{lens} growth: {counts}.")


if __name__ == "__main__":
    main()
