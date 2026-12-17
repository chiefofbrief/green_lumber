#!/usr/bin/env python3
"""
AI role sources: revenue script.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/ai_role_revenue.py" SYMBOL [SYMBOL ...] [--out DIR]

For each company: fetches its latest annual report (10-K, 20-F or 40-F) and latest 10-Q from SEC EDGAR
(either one alone is enough; filings older than two years are ignored), reads the revenue tables from each filing's XBRL tags, then adds FMP's
annual product breakdown as a check, and writes {SYMBOL}_revenue.md: the Revenue breakdown section.
A company with none of these filings gets the No SEC filings flag, followed by FMP's figures.
Needs the FMP_API_KEY environment variable.

Writes to part2_confirmed_ai_companies/5_ai_role_sources/parts/ in the output folder.
Default output folder: AI Watchlist 2.0/output.
"""

import json
from html import unescape
import os
import re
import sys
import time
import urllib.request
from datetime import date, timedelta

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
PARTS = os.path.join("part2_confirmed_ai_companies", "5_ai_role_sources", "parts")

# ---------------------------------------------------------------------------
# SEC download
# ---------------------------------------------------------------------------

USER_AGENT = "GL Research research@example.com"
SEC_DELAY = 0.2   # SEC asks for at most 10 requests a second
ANNUAL_FORMS = ["10-K", "20-F", "40-F"]
MAX_AGE = 730   # days; an older filing counts as no filing
NO_FILINGS = "No SEC filings: no 10-K, 10-Q, 20-F or 40-F in the last two years."


def sec_get(url, as_json=False):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    time.sleep(SEC_DELAY)
    with urllib.request.urlopen(req, timeout=45) as r:
        raw = r.read()
    return json.loads(raw) if as_json else raw.decode("utf-8", "ignore")


_TICKERS = {}


def get_cik(symbol):
    if not _TICKERS:
        for e in sec_get("https://www.sec.gov/files/company_tickers.json", as_json=True).values():
            _TICKERS[(e.get("ticker") or "").upper()] = str(e.get("cik_str", "")).zfill(10)
    return _TICKERS.get(symbol.upper())


def fetch_filings(symbol):
    """The latest annual report (10-K, 20-F or 40-F) and the latest 10-Q, as [(form, filed, period, html)].
    Either one alone is enough. Filings older than MAX_AGE days are ignored.
    An empty list means the company is flagged NO_FILINGS."""
    cik = get_cik(symbol)
    if not cik:
        return []
    recent = sec_get(f"https://data.sec.gov/submissions/CIK{cik}.json", as_json=True).get("filings", {}).get("recent", {})
    cols = ["form", "filingDate", "reportDate", "accessionNumber", "primaryDocument"]
    n = len(recent.get("form", []))
    filings = [{c: (recent.get(c, []) + [""] * n)[i] for c in cols} for i in range(n)]
    out = []
    cutoff = (date.today() - timedelta(days=MAX_AGE)).isoformat()
    for forms in (ANNUAL_FORMS, ["10-Q"]):
        found = [f for f in filings if f["form"] in forms and f["primaryDocument"] and f["filingDate"] >= cutoff]
        if found:
            d = max(found, key=lambda f: f["filingDate"])
            url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{d['accessionNumber'].replace('-', '')}/{d['primaryDocument']}"
            out.append((d["form"], d["filingDate"], d["reportDate"] or "", sec_get(url)))
    return out


# ---------------------------------------------------------------------------
# Revenue breakdown
# ---------------------------------------------------------------------------

# Revenue figures are read from the filing's inline XBRL tags (the raw filing HTML, before it is converted to text).
REVENUE_TAGS = ["us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax", "us-gaap:Revenues",
                "us-gaap:RevenueFromContractWithCustomerIncludingAssessedTax", "us-gaap:SalesRevenueNet",
                "ifrs-full:Revenue", "ifrs-full:RevenueFromContractsWithCustomers"]  # in order of preference
BREAKDOWN_LABELS = {"us-gaap:StatementBusinessSegmentsAxis": "Segment",
                    "srt:ProductOrServiceAxis": "Product", "ifrs-full:ProductsAndServicesAxis": "Product",
                    "ifrs-full:MarketsOfCustomersAxis": "Market"}
SEGMENT_FIGURE = ("srt:ConsolidationItemsAxis", "us-gaap:OperatingSegmentsMember")  # marks a segment figure; not a breakdown
LABEL_ORDER = ["Segment", "Market", "Product"]
PERIOD_ORDER = ["Quarter", "Six months", "Nine months", "Year"]
FMP_BASE = "https://financialmodelingprep.com/stable"
FMP_YEARS = 3
REVENUE_NOTE = "Rows can overlap (a product can sit inside a segment). Each % is of the company total for that period."


def _days(start, end):
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def _period_kind(days):
    if 80 <= days <= 100: return "Quarter"
    if 170 <= days <= 190: return "Six months"
    if 260 <= days <= 285: return "Nine months"
    if 330 <= days <= 400: return "Year"
    return None


def _readable(tag):
    name = re.sub(r"(Member|Axis)$", "", tag.split(":")[-1])
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)


def _contexts(html):
    out = {}
    for m in re.finditer(r'<(?:\w+:)?context\b[^>]*\bid="([^"]+)"(.*?)</(?:\w+:)?context>', html, re.S | re.I):
        body = m.group(2)
        if re.search(r"typedMember", body, re.I):
            continue
        start, end = re.search(r"startDate>\s*([\d-]+)", body), re.search(r"endDate>\s*([\d-]+)", body)
        if start and end:
            labels = re.findall(r'<(?:\w+:)?explicitMember[^>]*dimension="([^"]+)"[^>]*>\s*([^<\s]+)\s*<', body, re.I)
            out[m.group(1)] = (labels, start.group(1), end.group(1))
    return out


def _revenue_rows(html):
    """{(labels, start, end): (preference, value, unit)} for revenue figures carrying only breakdown labels."""
    ctx, rows = _contexts(html), {}
    for m in re.finditer(r"<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>", html, re.S | re.I):
        a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        if a.get("name") not in REVENUE_TAGS or a.get("contextRef") not in ctx:
            continue
        labels, start, end = ctx[a["contextRef"]]
        labels = [(axis, member) for axis, member in labels if (axis, member) != SEGMENT_FIGURE]
        if len(labels) > 2 or any(axis not in BREAKDOWN_LABELS for axis, _ in labels):
            continue
        if "zero" in a.get("format", ""):
            continue   # a dash standing for zero: no revenue to show
        text = unescape(re.sub(r"<[^>]+>", "", m.group(2))).replace(",", "")
        value = float(re.sub(r"[^\d.]", "", text) or 0) * 10 ** int(a.get("scale", "0") or 0)
        if a.get("sign") == "-":
            value = -value
        key = (tuple(sorted(((BREAKDOWN_LABELS[axis], _readable(member)) for axis, member in labels),
                            key=lambda t: LABEL_ORDER.index(t[0]))), start, end)
        pref = REVENUE_TAGS.index(a["name"])
        if key not in rows or pref < rows[key][0]:
            rows[key] = (pref, value, a.get("unitRef", ""))
    return rows


def _growth(value, prior):
    if prior is None or prior <= 0:
        return ""
    g = round((value / prior - 1) * 100)
    return f" · {'+' if g > 0 else ''}{g}%"


def filing_revenue(form, html):
    """Markdown tables of revenue by segment, product and market for every period the filing tags.
    Each cell: revenue · % of the company total · growth vs the same-length period a year earlier,
    both figures taken from this same filing."""
    rows = _revenue_rows(html)
    totals = {(s, e) for (labels, s, e) in rows if labels == () and _period_kind(_days(s, e))}
    if not totals:
        return [f"## {form}: no company revenue total tagged", ""]
    unit = next(u for (labels, s, e), (_, v, u) in rows.items() if labels == ()).upper().replace("U_", "")
    out = []
    for kind in PERIOD_ORDER:
        periods = sorted((p for p in totals if _period_kind(_days(*p)) == kind), key=lambda p: p[1], reverse=True)
        if not periods:
            continue

        def year_before(p):
            for q in periods:
                if 340 <= _days(q[1], p[1]) <= 390 and abs(_days(*q) - _days(*p)) <= 10:
                    return q
            return None

        labels_seen = sorted({labels for (labels, s, e) in rows if (s, e) in periods},
                             key=lambda l: (len(l), [k for k, _ in l], l[0][1] if len(l) == 2 else "",
                                            -rows.get((l, *periods[0]), (0, 0))[1]))
        out += [f"## {form}, {kind.lower()}, {unit} millions", "",
                "| Row | " + " | ".join(f"{kind} to {p[1]}" for p in periods) + " |",
                "|---|" + "---|" * len(periods)]
        for labels in labels_seen:
            cells = []
            for p in periods:
                r = rows.get((labels, *p))
                if not r:
                    cells.append("")
                    continue
                cell = f"{r[1] / 1e6:,.0f}"
                total = rows.get(((), *p))
                if labels and total and total[1]:
                    cell += f" · {r[1] / total[1] * 100:.0f}%"
                q = year_before(p)
                pr = rows.get((labels, *q)) if q else None
                cells.append(cell + _growth(r[1], pr[1] if pr else None))
            name = (" x ".join(k for k, _ in labels) + ": " + " / ".join(n for _, n in labels)) if labels else "Total"
            out.append(f"| {name} | " + " | ".join(cells) + " |")
        out.append("")
    return out


def fmp_revenue(symbol, api_key, filing_year_end=None):
    """FMP's annual product breakdown, last FMP_YEARS fiscal years, values only (a check on the filing figures).
    Skipped when FMP's latest year ends more than 400 days before the filing's latest annual period
    (or, with no filing, more than 548 days before today)."""
    url = f"{FMP_BASE}/revenue-product-segmentation?symbol={symbol}&apikey={api_key}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            data = json.load(r)
    except Exception as e:
        return [f"## FMP: request failed ({type(e).__name__})", ""]
    years = sorted((y for y in data if isinstance(y, dict) and y.get("date") and y.get("data")),
                   key=lambda y: y["date"], reverse=True)[:FMP_YEARS] if isinstance(data, list) else []
    if not years:
        return ["## FMP: no product breakdown", ""]
    ref, limit = (filing_year_end, 400) if filing_year_end else (date.today().isoformat(), 548)
    if _days(years[0]["date"], ref) > limit:
        return [f"## FMP: skipped, latest year ends {years[0]['date']} (out of date)", ""]
    cur = years[0].get("reportedCurrency", "")
    names = sorted({n for y in years for n in y["data"]}, key=lambda n: -(years[0]["data"].get(n) or 0))
    out = [f"## FMP, year, {cur} millions", "",
           "| Row | " + " | ".join(f"FY{y['fiscalYear']} to {y['date']}" for y in years) + " |",
           "|---|" + "---|" * len(years)]
    for n in names:
        out.append(f"| {n} | " + " | ".join(f"{y['data'][n] / 1e6:,.0f}" if isinstance(y["data"].get(n), (int, float)) else ""
                                          for y in years) + " |")
    return out + [""]


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def _demote(lines):
    return ["#" + line if line.startswith("## ") else line for line in lines]


def company_file(symbol, api_key):
    docs = fetch_filings(symbol)
    out = ["## Revenue breakdown", "", REVENUE_NOTE, ""]
    if not docs:
        out += [NO_FILINGS, ""]
    for form, filed, period, html in docs:
        out += _demote(filing_revenue(form, html))
    year_end = next((period for form, _, period, _ in docs if form in ANNUAL_FORMS and period), None)
    return out + _demote(fmp_revenue(symbol, api_key, year_end))


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__)
        sys.exit(1)
    api_key = os.environ.get("FMP_API_KEY")
    if not api_key:
        print("FMP_API_KEY is not set.")
        sys.exit(1)
    out_dir = os.path.join(out_dir, PARTS)
    os.makedirs(out_dir, exist_ok=True)
    for symbol in (a.strip().upper() for a in args):
        try:
            lines = company_file(symbol, api_key)
        except Exception as e:
            print(f"{symbol}: FAILED, {type(e).__name__}")
            continue
        with open(os.path.join(out_dir, f"{symbol}_revenue.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
