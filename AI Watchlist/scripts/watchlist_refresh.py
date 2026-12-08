#!/usr/bin/env python3
"""
Runs a refresh of the AI watchlist's reads in steps, one read at a time across all the
companies being refreshed.

Usage (from the repository root, with FMP_API_KEY set):
    python3 "AI Watchlist/scripts/watchlist_refresh.py" start --full SYMBOL ... --valuation SYMBOL ...
    python3 "AI Watchlist/scripts/watchlist_refresh.py" build "READ"
    python3 "AI Watchlist/scripts/watchlist_refresh.py" merge

start   Writes scratch/Refresh list.md (each company and its kind of refresh), then fetches
        the data: watchlist_numbers.py and watchlist_news.py for every company, and
        watchlist_filings.py for full-refresh companies.
build   Builds scratch/{READ}.md, the input table for one read: one row per company that
        needs the read, holding only the inputs its prompt names, and an empty output
        column. READ is one of: News, AI Role, Current growth, Potential growth,
        Financial status, Valuation, Overall case. Earlier reads come from the tables
        already filled; for valuation-refresh companies, Potential growth and Financial
        status come from Full Profiles.md. Outputs already filled in an existing table are kept.
merge   Checks every table is filled, then replaces each company's reads in Full Profiles.md
        (AI Role, Overall case, Potential growth, Valuation and Financial status for a full
        refresh; Valuation and Overall case for a valuation refresh), updates Sub-sectors,
        Last update and Change since update in the summary table in Watchlist.md, and
        deletes the files in scratch/.

Full refresh: all seven reads. Valuation refresh: News, Valuation and Overall case.
"""

import json
import os
import re
import subprocess
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
W = os.path.join(REPO, "AI Watchlist")
SCR = os.path.join(W, "scratch")
WATCHLIST = os.path.join(W, "Watchlist.md")
PROFILES = os.path.join(W, "Full Profiles.md")
LIST = os.path.join(SCR, "Refresh list.md")
REL = "AI Watchlist/scratch"

READS = ["News", "AI Role", "Current growth", "Potential growth", "Financial status", "Valuation", "Overall case"]
VALUATION_READS = {"News", "Valuation", "Overall case"}

# For each read: input columns, output columns. Input sources are resolved in value().
SPEC = {
    "News": (["News file"], ["News AI", "News Sentiment"]),
    "AI Role": (["Current sub-sectors", "Description", "Revenue by segment", "News AI", "Filings file"],
                ["Sub-sectors", "AI Role"]),
    "Current growth": (["Sales growth TTM", "Sales growth latest Q (YoY)", "TTM growth accel", "4Q growth accel",
                        "Gross margin vs 5-yr low", "Revenue by segment", "Statements file"], ["Current growth"]),
    "Potential growth": (["Sub-sectors", "AI Role", "Current growth", "Sales TTM", "Market cap", "Filings file"],
                         ["Potential growth"]),
    "Financial status": (["OCF margin (TTM)", "FCF margin (TTM)", "Capex (% of sales, TTM)", "CapEx / D&A", "SBC (% of sales, TTM)",
                          "FCF margin (last 5 FY)", "Share count change (YoY)", "Debt / OCF", "Net debt or net cash", "Cash runway",
                          "Gross margin vs 5-yr low", "Filings file", "Statements file"], ["Financial status"]),
    "Valuation": (["EV/sales", "P/E", "1-yr price change", "vs 52-week high", "Gross margin vs 5-yr low",
                   "News Sentiment", "Potential growth", "Statements file"], ["Valuation"]),
    "Overall case": (["Potential growth", "Valuation", "Financial status"], ["Overall case"]),
}
# Where an earlier read is found: the read table that writes it.
FROM_TABLE = {"News AI": "News", "News Sentiment": "News", "AI Role": "AI Role", "Sub-sectors": "AI Role",
              "Current growth": "Current growth", "Potential growth": "Potential growth",
              "Financial status": "Financial status", "Valuation": "Valuation"}
# Reads kept in Full Profiles.md, in the order of its sections.
PROFILE_READS = ["AI Role", "Overall case", "Potential growth", "Valuation", "Financial status"]


def cell(text):
    """Make text safe for one table cell: no pipes, paragraphs as <br><br>."""
    text = (text or "").strip().replace("|", "/")
    return "<br><br>".join(p.strip().replace("\n", " ") for p in re.split(r"\n\s*\n", text) if p.strip()) or "-"


def read_table(path):
    """Return (header, rows) for the first table in a markdown file; rows are dicts."""
    if not os.path.exists(path):
        return [], []
    lines = open(path, encoding="utf-8").read().split("\n")
    i = next((k for k, l in enumerate(lines) if l.startswith("| ")), None)
    if i is None:
        return [], []
    head = [x.strip() for x in lines[i].strip().strip("|").split("|")]
    rows = []
    for l in lines[i + 2:]:
        if not l.startswith("|"):
            break
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        rows.append(dict(zip(head, c + [""] * (len(head) - len(c)))))
    return head, rows


def write_table(path, title, note, head, rows):
    out = [f"# {title}", "", note, "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for r in rows:
        out.append("| " + " | ".join(r.get(h, "") for h in head) + " |")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


def refresh_list():
    _, rows = read_table(LIST)
    if not rows:
        sys.exit("No refresh list. Run the start command first.")
    return [(r["Symbol"], r["Refresh"]) for r in rows]


def watchlist_rows():
    _, rows = read_table_at(WATCHLIST, "| Symbol |")
    return {r["Symbol"]: r for r in rows}


def read_table_at(path, header_prefix):
    lines = open(path, encoding="utf-8").read().split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith(header_prefix))
    head = [x.strip() for x in lines[i].strip().strip("|").split("|")]
    rows = []
    for l in lines[i + 2:]:
        if not l.startswith("|"):
            break
        rows.append(dict(zip(head, [x.strip() for x in l.strip().strip("|").split("|")])))
    return head, rows


def profile_sections(sym):
    """The company's sections in Full Profiles.md, as {name: text}."""
    t = open(PROFILES, encoding="utf-8").read()
    m = re.search(rf"(?m)^## {re.escape(sym)} — .*$", t)
    if not m:
        return {}
    end = re.search(r"(?m)^## ", t[m.end():])
    body = t[m.end(): m.end() + end.start()] if end else t[m.end():]
    secs = {}
    for part in re.split(r"(?m)^### ", body)[1:]:
        name, _, text = part.partition("\n")
        secs[name.strip()] = text.strip()
    return secs


def value(col, sym, kind, figures, wl):
    if col == "News file":
        return f"`{REL}/{sym}_news.md`"
    if col == "Filings file":
        return f"`{REL}/{sym}_filings.md`"
    if col == "Statements file":
        return f"`{REL}/{sym}_statements.json`"
    if col == "Current sub-sectors":
        return wl.get(sym, {}).get("Sub-sectors", "-")
    if col in FROM_TABLE:
        if kind == "valuation" and col in ("Potential growth", "Financial status"):
            return cell(profile_sections(sym).get(col, ""))
        src = FROM_TABLE[col]
        _, rows = read_table(os.path.join(SCR, f"{src}.md"))
        v = next((r.get(col, "") for r in rows if r["Symbol"] == sym), "")
        if not v:
            sys.exit(f"{sym}: {col} is missing. Fill the {src} table before building this one.")
        return v
    return cell(figures.get(col, "-"))


def start(args):
    full, val, cur = [], [], None
    for a in args:
        if a == "--full":
            cur = full
        elif a == "--valuation":
            cur = val
        elif cur is not None:
            cur.append(a.upper())
    if not full and not val:
        sys.exit(__doc__)
    os.makedirs(SCR, exist_ok=True)
    rows = [{"Symbol": s, "Refresh": "full"} for s in full] + [{"Symbol": s, "Refresh": "valuation"} for s in val]
    write_table(LIST, "Refresh list", f"Started {date.today().isoformat()}.", ["Symbol", "Refresh"], rows)
    py = sys.executable
    run = lambda script, syms: subprocess.run([py, os.path.join(HERE, script)] + syms, check=False)
    run("watchlist_numbers.py", full + val)
    run("watchlist_news.py", full + val)
    if full:
        run("watchlist_filings.py", full)
    missing = [s for s in full + val if not os.path.exists(os.path.join(SCR, f"{s}_figures.json"))]
    missing += [s for s in full if not os.path.exists(os.path.join(SCR, f"{s}_filings.md"))]
    print(f"\nRefresh list written: {len(full)} full, {len(val)} valuation.")
    if missing:
        print("Missing data for:", ", ".join(sorted(set(missing))))


def build(read):
    if read not in SPEC:
        sys.exit(f"Unknown read. Use one of: {', '.join(READS)}")
    ins, outs = SPEC[read]
    path = os.path.join(SCR, f"{read}.md")
    _, existing = read_table(path)
    kept = {r["Symbol"]: r for r in existing}
    wl = watchlist_rows()
    rows = []
    for sym, kind in refresh_list():
        if kind == "valuation" and read not in VALUATION_READS:
            continue
        fp = os.path.join(SCR, f"{sym}_figures.json")
        figures = json.load(open(fp, encoding="utf-8")) if os.path.exists(fp) else {}
        r = {"Symbol": sym, "Company": wl.get(sym, {}).get("Company", sym)}
        for c in ins:
            r[c] = value(c, sym, kind, figures, wl)
        for c in outs:
            r[c] = kept.get(sym, {}).get(c, "")
        rows.append(r)
    note = (f"Input table for the {read} prompt in `AI Watchlist/Refresh Prompts.md`. "
            f"Fill the empty column(s) ({', '.join(outs)}) for every row.")
    write_table(path, read, note, ["Symbol", "Company"] + ins + outs, rows)
    print(f"{read}: {len(rows)} rows written to {REL}/{read}.md")


def replace_section(text, sym, name, new):
    m = re.search(rf"(?m)^## {re.escape(sym)} — .*$", text)
    if not m:
        raise ValueError(f"{sym} not found in Full Profiles.md")
    end = re.search(r"(?m)^## ", text[m.end():])
    stop = m.end() + end.start() if end else len(text)
    body = text[m.end():stop]
    s = re.search(rf"(?m)^### {re.escape(name)}\n", body)
    if not s:
        raise ValueError(f"{sym}: no {name} section in Full Profiles.md")
    nxt = re.search(r"(?m)^### ", body[s.end():])
    e = s.end() + nxt.start() if nxt else len(body)
    paras = "\n\n".join(p.strip() for p in new.split("<br><br>") if p.strip())
    body = body[:s.end()] + "\n" + paras + "\n\n" + body[e:].lstrip("\n")
    return text[:m.end()] + body.rstrip("\n") + ("\n\n" if end else "\n") + text[stop:]


def merge():
    items = refresh_list()
    tables = {r: {x["Symbol"]: x for x in read_table(os.path.join(SCR, f"{r}.md"))[1]} for r in READS}
    missing = []
    for sym, kind in items:
        for r in READS:
            if kind == "valuation" and r not in VALUATION_READS:
                continue
            for c in SPEC[r][1]:
                if not tables[r].get(sym, {}).get(c, "").strip():
                    missing.append(f"{sym} {c}")
    if missing:
        sys.exit("Not merged. Empty outputs: " + ", ".join(missing))
    t = open(PROFILES, encoding="utf-8").read()
    for sym, kind in items:
        for name in PROFILE_READS:
            if kind == "valuation" and name not in VALUATION_READS:
                continue
            t = replace_section(t, sym, name, tables[name][sym][name])
    with open(PROFILES, "w", encoding="utf-8") as fh:
        fh.write(t)
    lines = open(WATCHLIST, encoding="utf-8").read().split("\n")
    hi = next(k for k, l in enumerate(lines) if l.startswith("| Symbol |"))
    head = [x.strip() for x in lines[hi].strip().strip("|").split("|")]
    kinds = dict(items)
    today = date.today().isoformat()
    j = hi + 2
    while j < len(lines) and lines[j].startswith("|"):
        c = [x.strip() for x in lines[j].strip().strip("|").split("|")]
        r = dict(zip(head, c))
        sym = r["Symbol"]
        if sym in kinds:
            if kinds[sym] == "full":
                r["Sub-sectors"] = tables["AI Role"][sym]["Sub-sectors"]
            r["Last update"] = today
            r["Change since update"] = "+0.0%"
            lines[j] = "| " + " | ".join(r[h] for h in head) + " |"
        j += 1
    with open(WATCHLIST, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    for f in os.listdir(SCR):
        os.remove(os.path.join(SCR, f))
    print(f"Merged {len(items)} companies into Full Profiles.md and Watchlist.md; scratch/ cleared.")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("start", "build", "merge"):
        sys.exit(__doc__)
    if sys.argv[1] == "start":
        start(sys.argv[2:])
    elif sys.argv[1] == "build":
        build(" ".join(sys.argv[2:]))
    else:
        merge()


if __name__ == "__main__":
    main()
