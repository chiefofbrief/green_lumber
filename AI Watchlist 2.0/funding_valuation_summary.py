#!/usr/bin/env python3
"""
Funding and valuation summary: every judge's answer for the high growth AI companies, in one table.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/funding_valuation_summary.py" [--out DIR]

Checks that every company in high_growth_ai_companies.csv has:
    a complete financial status judge file   part4_funding_valuation/21_financial_status_judge/{SYMBOL}_financial_status_judge.md:
                                             starts with "# SYMBOL:", with a Decision line from FS_DECISIONS and a Reason line with text
    a complete valuation judge file          part4_funding_valuation/21_valuation_judge/{SYMBOL}_valuation_judge.md:
                                             starts with "# SYMBOL:", with Current growth and Potential growth lines from
                                             VALUATION_ANSWERS, and a reason line with text for each
    a valuation sources file with a price date   part4_funding_valuation/18_valuation_sources/{SYMBOL}_valuation_sources.md
If any check fails, it lists every problem and writes nothing. Otherwise it writes, in industry order:
    funding_valuation_summary.csv   at the top of the output folder: every company, with the columns of
                                    high_growth_ai_companies.csv plus financial_status, valuation_current,
                                    valuation_potential and price_date (the date of the price the valuation read used)
    financial_status_judged_all.md  in part4_funding_valuation/22_funding_valuation_summary/: every financial status
                                    judgment, for reference
    valuation_judged_all.md         in the same folder: every valuation judgment, for reference
Makes no API calls.

Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
FS_DECISIONS = ["yes, even in a downturn", "yes, only in good times", "no, but funded", "no"]
VALUATION_ANSWERS = ["well below", "below", "in line", "above", "well above"]
JUDGES = {  # judge: (folder, {field: allowed answers, or None for free text})
    "financial_status": ("21_financial_status_judge", {"Decision": FS_DECISIONS, "Reason": None}),
    "valuation": ("21_valuation_judge", {"Current growth": VALUATION_ANSWERS, "Current growth reason": None,
                                         "Potential growth": VALUATION_ANSWERS, "Potential growth reason": None}),
}


def judgment(symbol, path, fields):
    """(values, problems) for the judge file at path; an empty problems list means it is complete."""
    if not os.path.exists(path):
        return {}, ["no judge file"]
    text = open(path, encoding="utf-8").read().strip()
    problems, values = [], {"text": text}
    if not text.startswith(f"# {symbol}:"):
        problems.append(f"first line is not '# {symbol}: Company Name'")
    for name, allowed in fields.items():
        m = re.search(rf"^{name}:[ \t]*(.*)$", text, re.M)
        values[name] = m.group(1).strip() if m else ""
        if not m:
            problems.append(f"no {name} line")
        elif not values[name]:
            problems.append(f"empty {name} line")
        elif allowed and values[name] not in allowed:
            problems.append(f"{name} is '{values[name]}', not one of {allowed}")
    return values, problems


def price_date(path):
    """The 'Price as of' date in a valuation sources file, as YYYY-MM-DD; None if missing."""
    if not os.path.exists(path):
        return None
    m = re.search(r"Price as of (\w{3} \d{2}, \d{4})", open(path, encoding="utf-8").read())
    return datetime.strptime(m.group(1), "%b %d, %Y").date().isoformat() if m else None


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
    step_dir = os.path.join(part_dir, "22_funding_valuation_summary")
    companies_path = os.path.join(out_dir, "high_growth_ai_companies.csv")
    if not os.path.exists(companies_path):
        print("No high_growth_ai_companies.csv in the output folder.")
        sys.exit(1)
    with open(companies_path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        columns = reader.fieldnames + ["financial_status", "valuation_current", "valuation_potential", "price_date"]
        rows = sorted(reader, key=lambda r: (r["industry"], r["company_name"]))
    failed, judged = [], {name: [] for name in JUDGES}
    for row in rows:
        symbol = row["symbol"]
        for name, (folder, fields) in JUDGES.items():
            path = os.path.join(part_dir, folder, f"{symbol}_{name}_judge.md")
            values, problems = judgment(symbol, path, fields)
            if problems:
                failed.append(f"{name.replace('_', ' ')} judge, {symbol}: {'; '.join(problems)}")
                continue
            judged[name].append(values["text"])
            if name == "financial_status":
                row["financial_status"] = values["Decision"]
            else:
                row["valuation_current"] = values["Current growth"]
                row["valuation_potential"] = values["Potential growth"]
        row["price_date"] = price_date(os.path.join(part_dir, "18_valuation_sources", f"{symbol}_valuation_sources.md"))
        if not row["price_date"]:
            failed.append(f"valuation sources, {symbol}: no file or no 'Price as of' date")
    if failed:
        print(f"{len(failed)} problems. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    with open(os.path.join(out_dir, "funding_valuation_summary.csv"), "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    os.makedirs(step_dir, exist_ok=True)
    for name in JUDGES:
        with open(os.path.join(step_dir, f"{name}_judged_all.md"), "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(judged[name]) + "\n")
    print(f"{len(rows)} companies in funding_valuation_summary.csv.")
    for column, answers in (("financial_status", FS_DECISIONS), ("valuation_current", VALUATION_ANSWERS),
                            ("valuation_potential", VALUATION_ANSWERS)):
        print(f"{column}: " + ", ".join(f"{a} {sum(r[column] == a for r in rows)}" for a in answers) + ".")


if __name__ == "__main__":
    main()
