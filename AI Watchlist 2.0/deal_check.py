#!/usr/bin/env python3
"""
Deal check: applies the deals rule to the facts the Deal facts prompt recorded, and writes the record.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/deal_check.py" [--out DIR]

Reads, in the output folder:
    investable_ai_companies.csv
    part5_priority/deal_sources/deal_sources_summary.csv   (each company's value, latest quarter end, to_read)
    part5_priority/deal_facts/deal_facts.md                (one row per deal)
Writes part5_priority/deal_check/deal_check.csv: one row per company the prompt read, kept or set aside, with why.

A company is set aside if, on the run date:
    1. it is being acquired or merged, and the deal is pending or has completed; or
    2. its pending deals (buying, merging, selling or spinning off) total at least SHARE of its own value; or
    3. such deals completed after its latest quarter end total at least SHARE of its own value.
Rules 2 and 3 are added together. Deals called off, and deals completed on or before the latest quarter end, are ignored.
A deal with no value, or a company with no value, can't be size-tested: the company is kept, with a warning.
It stops, listing every problem, and writes nothing if the facts are incomplete or malformed (see check()).
"""

import csv
import os
import re
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SOURCES = os.path.join("part5_priority", "deal_sources", "deal_sources_summary.csv")
FACTS = os.path.join("part5_priority", "deal_facts", "deal_facts.md")
STEP = os.path.join("part5_priority", "deal_check")

SHARE = 1 / 3         # a deal at least this share of the company's own value is large
ROLES = {"being acquired or merged", "buying or merging", "selling or spinning off", "none"}
STATUSES = {"pending", "completed", "called off"}
COLUMNS = ["Symbol", "Role", "Counterparty", "Status", "Signed", "Completed", "Deal value ($M)", "Value source", "Note"]


def read_facts(path):
    """The deal_facts.md table as a list of dicts, with the line number of each row."""
    rows, header = [], None
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        if not line.startswith("|") or re.fullmatch(r"\|[\s\-|:]+\|", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        rows.append({"line": n, **dict(zip(header, cells + [""] * (len(header) - len(cells))))})
    return header, rows


def is_date(v):
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", v)) and bool(date.fromisoformat(v))
    except ValueError:
        return False


def check(header, facts, to_read):
    problems = []
    if header != COLUMNS:
        problems.append(f"deal_facts.md: the table's columns are {header}, not {COLUMNS}")
        return problems
    seen = {r["Symbol"] for r in facts}
    problems += [f"{s}: marked to_read but has no row in deal_facts.md" for s in sorted(to_read - seen)]
    problems += [f"{s}: has rows in deal_facts.md but isn't marked to_read" for s in sorted(seen - to_read)]
    for r in facts:
        where = f"deal_facts.md line {r['line']} ({r['Symbol']})"
        if r["Role"] not in ROLES:
            problems.append(f"{where}: Role '{r['Role']}' isn't one of {sorted(ROLES)}")
        if r["Role"] == "none":
            continue
        if r["Status"] not in STATUSES:
            problems.append(f"{where}: Status '{r['Status']}' isn't one of {sorted(STATUSES)}")
        for col in ("Signed", "Completed"):
            if r[col] and not is_date(r[col]):
                problems.append(f"{where}: {col} '{r[col]}' isn't a YYYY-MM-DD date")
        if r["Status"] == "completed" and not r["Completed"]:
            problems.append(f"{where}: completed but no Completed date")
        v = r["Deal value ($M)"].replace(",", "")
        if v and not re.fullmatch(r"\d+(\.\d+)?", v):
            problems.append(f"{where}: Deal value '{r['Deal value ($M)']}' isn't a number")
    return problems


def judge(symbol, deals, value, quarter_end):
    """(outcome, rule, deals counted, total $M, share, reason, warning) for one company."""
    taken = [d for d in deals if d["Role"] == "being acquired or merged" and d["Status"] in ("pending", "completed")]
    if taken:
        d = taken[0]
        return ("set aside", "being acquired or merged", f"{d['Counterparty']}, {d['Status']}", "", "",
                f"Being acquired or merged: {d['Counterparty']}, signed {d['Signed'] or 'n/a'}"
                + (f", completed {d['Completed']}." if d["Status"] == "completed" else ", pending."), "")
    counted = [d for d in deals if d["Role"] in ("buying or merging", "selling or spinning off")
               and (d["Status"] == "pending"
                    or (d["Status"] == "completed" and quarter_end and d["Completed"] > quarter_end))]
    if not [d for d in deals if d["Role"] != "none"]:
        return "kept", "", "", "", "", "No deal.", ""
    if not quarter_end and any(d["Status"] == "completed" and d["Role"] != "being acquired or merged" for d in deals):
        return ("kept", "", "", "", "", "Not tested: no latest quarter end to date its completed deals against.",
                f"{symbol}: completed deals not tested (no latest quarter end)")
    if not counted:
        return "kept", "", "", "", "", "No pending deal, and none completed after the latest quarter ended.", ""
    names = "; ".join(f"{d['Counterparty']}, {d['Status']}" + (f" {d['Completed']}" if d["Completed"] else "")
                      for d in counted)
    missing = [d["Counterparty"] for d in counted if not d["Deal value ($M)"]]
    if missing or not value:
        why = "no company value" if not value else "no deal value for " + ", ".join(missing)
        return ("kept", "", names, "", "", f"Not tested: {why}.", f"{symbol}: not size-tested ({why})")
    total = sum(float(d["Deal value ($M)"].replace(",", "")) for d in counted)
    share = total * 1e6 / value
    if share >= SHARE:
        rule = "large deal pending" if any(d["Status"] == "pending" for d in counted) else "large deal completed after the latest quarter"
        return ("set aside", rule, names, f"{total:,.0f}", f"{share:.1%}",
                f"Deals counted total {share:.1%} of its value, at least a third.", "")
    return ("kept", "", names, f"{total:,.0f}", f"{share:.1%}", f"Deals counted total {share:.1%} of its value, under a third.", "")


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
    paths = {"list": os.path.join(out_dir, "investable_ai_companies.csv"),
             "sources": os.path.join(out_dir, SOURCES), "facts": os.path.join(out_dir, FACTS)}
    missing = [p for p in paths.values() if not os.path.exists(p)]
    if missing:
        print("Missing: " + ", ".join(missing))
        sys.exit(1)
    companies = list(csv.DictReader(open(paths["list"], encoding="utf-8", newline="")))
    summary = {r["symbol"]: r for r in csv.DictReader(open(paths["sources"], encoding="utf-8", newline=""))}
    header, facts = read_facts(paths["facts"])
    problems = [f"{r['symbol']}: in investable_ai_companies.csv but not in deal_sources_summary.csv"
                for r in companies if r["symbol"] not in summary]
    to_read = {s for s, r in summary.items() if r["to_read"] == "yes"}
    problems += check(header, facts, to_read)
    if problems:
        print(f"{len(problems)} problems, nothing written:")
        print("\n".join("  " + p for p in problems))
        sys.exit(1)
    out, warnings = [], []
    for c in companies:
        s = c["symbol"]
        if s not in to_read:
            continue
        info = summary[s]
        value = float(info["value_usd"]) if info["value_usd"] else None
        outcome, rule, names, total, share, reason, warning = judge(
            s, [d for d in facts if d["Symbol"] == s], value, info["latest_quarter_end"])
        if warning:
            warnings.append(warning)
        out.append({"symbol": s, "company_name": c["company_name"], "outcome": outcome, "rule": rule,
                    "deals_counted": names, "deal_total_musd": total,
                    "company_value_musd": f"{value / 1e6:,.0f}" if value else "", "share_of_value": share,
                    "latest_quarter_end": info["latest_quarter_end"], "reason": reason})
    step_dir = os.path.join(out_dir, STEP)
    os.makedirs(step_dir, exist_ok=True)
    with open(os.path.join(step_dir, "deal_check.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]) if out else ["symbol"])
        w.writeheader()
        w.writerows(out)
    aside = [r for r in out if r["outcome"] == "set aside"]
    by_rule = {}
    for r in aside:
        by_rule.setdefault(r["rule"], []).append(r["symbol"])
    print(f"{len(companies)} checked | {len(companies) - len(aside)} kept | {len(aside)} set aside: "
          + "; ".join(f"{', '.join(v)} ({k})" for k, v in by_rule.items()))
    for w_ in warnings:
        print("WARNING " + w_)


if __name__ == "__main__":
    main()
