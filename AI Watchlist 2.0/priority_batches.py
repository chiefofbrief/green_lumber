#!/usr/bin/env python3
"""
Priority batches: the tables and batches for the investment case judges and the priority judge.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/priority_batches.py" [--out DIR]

Reads, in the output folder:
    investable_ai_companies.csv
    part5_priority/deal_check/deal_check.csv
Drops the companies the deal check set aside, and checks that every file the case judges read at rungs 2 and 3
exists for every company kept. If anything is wrong, it lists every problem and writes nothing. Otherwise it
writes, in part5_priority/priority_batches/, one row per company kept, in industry order:
    current_case_table.csv     symbol, company_name, industry, subsectors, current_growth, valuation_current, funding
    potential_case_table.csv   the same, with potential_growth and valuation_potential
    priority_table.csv         both lenses' columns
and, for each rung in RUNGS, the same batches of BATCH_SIZE in three files:
    rung_N/current_case_judge_batches.md, rung_N/potential_case_judge_batches.md, rung_N/priority_judge_batches.md
Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
DEALS = os.path.join("part5_priority", "deal_check", "deal_check.csv")
STEP = os.path.join("part5_priority", "priority_batches")

BATCH_SIZE = 10        # companies per judge session
RUNGS = (1, 2, 3)      # the rungs the case judges and the priority judge run at

BASE = ["symbol", "company_name", "industry", "subsectors"]
TABLES = {
    "current_case_table.csv": BASE + ["current_growth", "valuation_current", "funding"],
    "potential_case_table.csv": BASE + ["potential_growth", "valuation_potential", "funding"],
    "priority_table.csv": BASE + ["current_growth", "potential_growth", "valuation_current", "valuation_potential",
                                  "funding"],
}
BATCH_FILES = ["current_case_judge_batches.md", "potential_case_judge_batches.md", "priority_judge_batches.md"]

# The files the case judges read at rungs 2 and 3, for each company.
NEEDED = [
    os.path.join("part3_growth", "current_growth_judge", "{s}_current_growth_judge.md"),
    os.path.join("part3_growth", "potential_growth_judge", "{s}_potential_growth_judge.md"),
    os.path.join("part4_funding_valuation", "valuation_judge", "{s}_valuation_judge.md"),
    os.path.join("part4_funding_valuation", "funding_judge", "{s}_funding_judge.md"),
    os.path.join("part2_confirmed_ai_companies", "ai_role_read", "{s}_ai_role_read.md"),
    os.path.join("part3_growth", "current_growth_read", "{s}_current_growth_read.md"),
    os.path.join("part3_growth", "potential_growth_read", "{s}_potential_growth_read.md"),
    os.path.join("part4_funding_valuation", "valuation_read", "{s}_valuation_read.md"),
    os.path.join("part4_funding_valuation", "funding_read", "{s}_funding_read.md"),
]


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        out_dir = args[args.index("--out") + 1]
    list_path, deals_path = os.path.join(out_dir, "investable_ai_companies.csv"), os.path.join(out_dir, DEALS)
    missing = [p for p in (list_path, deals_path) if not os.path.exists(p)]
    if missing:
        print("Missing: " + ", ".join(missing))
        sys.exit(1)
    companies = read_csv(list_path)
    deals = read_csv(deals_path)
    symbols = {c["symbol"] for c in companies}

    problems = []
    columns = set(companies[0]) if companies else set()
    problems += [f"investable_ai_companies.csv: no {c} column" for c in sorted(set(TABLES["priority_table.csv"]) - columns)]
    problems += [f"deal_check.csv: {d['symbol']} isn't in investable_ai_companies.csv" for d in deals
                 if d["symbol"] not in symbols]
    problems += [f"deal_check.csv: {d['symbol']} has outcome '{d['outcome']}', not kept or set aside" for d in deals
                 if d["outcome"] not in ("kept", "set aside")]
    aside = {d["symbol"] for d in deals if d["outcome"] == "set aside"}
    kept = sorted([c for c in companies if c["symbol"] not in aside], key=lambda c: (c["industry"], c["company_name"]))
    for c in kept:
        for pattern in NEEDED:
            path = os.path.join(out_dir, pattern.format(s=c["symbol"]))
            if not os.path.exists(path) or os.path.getsize(path) == 0:
                problems.append(f"{c['symbol']}: {os.path.relpath(path, out_dir)} is missing or empty")
    if problems:
        print(f"{len(problems)} problems, nothing written:")
        print("\n".join("  " + p for p in problems))
        sys.exit(1)

    step_dir = os.path.join(out_dir, STEP)
    os.makedirs(step_dir, exist_ok=True)
    for name, cols in TABLES.items():
        with open(os.path.join(step_dir, name), "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(kept)
    order = [c["symbol"] for c in kept]
    lines = [f"Batch {n // BATCH_SIZE + 1}: {', '.join(order[n:n + BATCH_SIZE])}"
             for n in range(0, len(order), BATCH_SIZE)]
    for rung in RUNGS:
        rung_dir = os.path.join(step_dir, f"rung_{rung}")
        os.makedirs(rung_dir, exist_ok=True)
        for name in BATCH_FILES:
            with open(os.path.join(rung_dir, name), "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines) + "\n")
    print(f"{len(companies)} companies | {len(companies) - len(kept)} set aside | {len(kept)} kept | "
          f"{len(lines)} batches of up to {BATCH_SIZE}, for rungs {', '.join(map(str, RUNGS))}")


if __name__ == "__main__":
    main()
