#!/usr/bin/env python3
"""
Investable AI companies: every funding and valuation answer for the high growth AI companies, and the companies kept.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/investable_ai_companies.py" [--out DIR]

Checks that every company in high_growth_ai_companies.csv has:
    a complete funding judge file                part4_funding_valuation/funding_judge/{SYMBOL}_funding_judge.md:
                                             starts with "# SYMBOL:", with a Decision line from FUNDING_DECISIONS and a Reason line with text
    a complete valuation judge file              part4_funding_valuation/valuation_judge/{SYMBOL}_valuation_judge.md:
                                             starts with "# SYMBOL:", with Current growth and Potential growth lines from
                                             VALUATION_ANSWERS, and a reason line with text for each
    a valuation sources file with a price date   part4_funding_valuation/valuation_sources/{SYMBOL}_valuation_sources.md
If any check fails, it lists every problem and writes nothing. Otherwise it writes, in industry order:
    investable_ai_companies.csv      at the top of the output folder: the kept companies, those whose funding is not in
                                     DROP_FUNDING and whose valuation answers are not both in DROP_VALUATION, with the
                                     columns of high_growth_ai_companies.csv plus funding, valuation_current,
                                     valuation_potential and price_date (the date of the price the valuation read used)
    funding_valuation_judged_all.csv in part4_funding_valuation/investable_ai_companies/: every company, with the same
                                     columns, for reference
    funding_judged_all.md            in the same folder: every funding judgment, for reference
    valuation_judged_all.md          in the same folder: every valuation judgment, for reference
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
FUNDING_DECISIONS = ["yes, even in a downturn", "yes, only in good times", "no, but funded", "no"]
VALUATION_ANSWERS = ["well below", "below", "in line", "above", "well above"]
DROP_FUNDING = ["no"]                    # a company with this funding answer is not kept
DROP_VALUATION = ["above", "well above"]  # a company with both valuation answers among these is not kept
JUDGES = {  # judge: (folder, {field: allowed answers, or None for free text})
    "funding": ("funding_judge", {"Decision": FUNDING_DECISIONS, "Reason": None}),
    "valuation": ("valuation_judge", {"Current growth": VALUATION_ANSWERS, "Current growth reason": None,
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
    step_dir = os.path.join(part_dir, "investable_ai_companies")
    companies_path = os.path.join(out_dir, "high_growth_ai_companies.csv")
    if not os.path.exists(companies_path):
        print("No high_growth_ai_companies.csv in the output folder.")
        sys.exit(1)
    with open(companies_path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        columns = reader.fieldnames + ["funding", "valuation_current", "valuation_potential", "price_date"]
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
            if name == "funding":
                row["funding"] = values["Decision"]
            else:
                row["valuation_current"] = values["Current growth"]
                row["valuation_potential"] = values["Potential growth"]
        row["price_date"] = price_date(os.path.join(part_dir, "valuation_sources", f"{symbol}_valuation_sources.md"))
        if not row["price_date"]:
            failed.append(f"valuation sources, {symbol}: no file or no 'Price as of' date")
    if failed:
        print(f"{len(failed)} problems. Nothing written.")
        print("\n".join(failed))
        sys.exit(1)
    kept = [r for r in rows if r["funding"] not in DROP_FUNDING
            and not (r["valuation_current"] in DROP_VALUATION and r["valuation_potential"] in DROP_VALUATION)]
    os.makedirs(step_dir, exist_ok=True)
    for path, table in ((os.path.join(out_dir, "investable_ai_companies.csv"), kept),
                        (os.path.join(step_dir, "funding_valuation_judged_all.csv"), rows)):
        with open(path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=columns)
            writer.writeheader()
            writer.writerows(table)
    for name in JUDGES:
        with open(os.path.join(step_dir, f"{name}_judged_all.md"), "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(judged[name]) + "\n")
    print(f"{len(rows)} judged, {len(kept)} kept in investable_ai_companies.csv.")
    for column, answers in (("funding", FUNDING_DECISIONS), ("valuation_current", VALUATION_ANSWERS),
                            ("valuation_potential", VALUATION_ANSWERS)):
        print(f"{column}: " + ", ".join(f"{a} {sum(r[column] == a for r in rows)}" for a in answers) + ".")


if __name__ == "__main__":
    main()
