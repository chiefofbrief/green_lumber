#!/usr/bin/env python3
"""
Deal sources: the SEC filings the Deal facts prompt works from, for every investable AI company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/deal_sources.py" [--out DIR]
        Every company in investable_ai_companies.csv at the top of the output folder.
    python3 "AI Watchlist 2.0/deal_sources.py" SYMBOL [SYMBOL ...] [--out DIR]
        Only these companies; the summary file is left as it is.

Writes to part5_priority/deal_sources/ in the output folder:
    {SYMBOL}_deal_sources.md: one per company with a flagged filing (see below), with a header (value, price date,
        latest quarter end), the deal filings, and the passages with deal language.
    deal_sources_summary.csv: every company, with its value, price date, latest quarter end, what was found, and
        to_read: yes for the companies the Deal facts prompt reads, those flagged or with no SEC filings.
A filing is flagged if, in the LOOKBACK_DAYS before today, it is a deal form (merger proxy, tender offer filing,
425, S-4 or F-4); an 8-K reporting item 1.01 or 2.01 whose Item 1.01 or 2.01 section has merger or purchase-agreement
language; or a 6-K whose text has deal language.
A company's value is today's price x the larger of FMP's current share count and its latest quarter's shares
(the smaller of basic and diluted), as in the Valuation sources step.
Needs the FMP_API_KEY environment variable. Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import re
import sys
import time
from datetime import date, timedelta

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
STEP = os.path.join("part5_priority", "deal_sources")

BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
SEC_HEADERS = {"User-Agent": "pipeline-data-check research@example.com"}
DELAY = 0.25          # seconds between FMP requests
SEC_DELAY = 0.15      # seconds between SEC requests (SEC allows 10 a second)
RETRIES = 3
LOOKBACK_DAYS = 548   # 18 months of filings
READ_8K = 120_000     # how much of each 8-K is read
READ_6K = 300_000     # how much of each 6-K is read
SECTION = 4_000       # characters searched after an 8-K's "Item 1.01" or "Item 2.01" heading
CONTEXT = 500         # characters kept on each side of a match
MAX_PASSAGES = 2      # passages kept per filing

DEAL_FORMS = {"PREM14A", "DEFM14A", "PREM14C", "DEFM14C", "SC 14D9", "SC TO-T", "SC TO-C", "SC 13E3",
              "425", "S-4", "F-4"}
SCAN_ITEMS = ("1.01", "2.01")   # 8-K items that announce (1.01) or complete (2.01) a deal; only their sections are searched
TERMS_8K = re.compile(
    r"(?i)(agreement and plan of merger|merger agreement|business combination agreement|stock purchase agreement"
    r"|equity purchase agreement|share purchase agreement|asset purchase agreement|purchase agreement[^.]{0,80}acqui"
    r"|to acquire|will acquire|acquisition of)")
TERMS_6K = re.compile(
    r"(?i)(agreement and plan of merger|merger agreement|definitive agreement to acquire|agreed to acquire|will acquire"
    r"|to be acquired|business combination|scheme of arrangement|tender offer|public offer for|takeover"
    r"|share purchase agreement)")
HEADER_ROLE = re.compile(r"(SUBJECT COMPANY|FILED BY|FILER):\s+COMPANY DATA:\s+COMPANY CONFORMED NAME:\s+([^\n]+)")


# ---------------------------------------------------------------------------
# Fetching
# ---------------------------------------------------------------------------

def fmp(endpoint, symbol, **params):
    query = "".join(f"&{k}={v}" for k, v in params.items())
    url = f"{BASE}/{endpoint}?symbol={requests.utils.quote(symbol)}{query}&apikey={API_KEY}"
    for attempt in range(RETRIES):
        time.sleep(DELAY)
        try:
            r = requests.get(url, timeout=60)
            if r.status_code == 429:
                time.sleep(5 * (attempt + 1))
                continue
            return r.json() if r.status_code == 200 else None
        except requests.exceptions.RequestException:
            time.sleep(2 * (attempt + 1))
    return None


def sec(url, as_json=True, limit=None):
    for attempt in range(RETRIES):
        time.sleep(SEC_DELAY)
        try:
            r = requests.get(url, headers=SEC_HEADERS, timeout=60, stream=limit is not None)
            if r.status_code == 429:
                time.sleep(5 * (attempt + 1))
                continue
            if r.status_code != 200:
                return None
            if as_json:
                return r.json()
            raw = r.raw.read(limit, decode_content=True) if limit else r.content
            return raw.decode("latin-1")
        except requests.exceptions.RequestException:
            time.sleep(2 * (attempt + 1))
    return None


def num(v):
    try:
        return None if v is None else float(v)
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------------------
# The two numbers the rule needs
# ---------------------------------------------------------------------------

def value_and_quarter(symbol):
    """(value in US dollars, price date, latest quarter end, note). Value as in the Valuation sources step."""
    inc = fmp("income-statement", symbol, period="quarter", limit=1)
    quote = fmp("quote", symbol)
    q = quote[0] if isinstance(quote, list) and quote else {}
    price, cap = num(q.get("price")), num(q.get("marketCap"))
    row = inc[0] if isinstance(inc, list) and inc else {}
    quarter_end = (row.get("date") or "")[:10]
    counts = [num(row.get(k)) for k in ("weightedAverageShsOut", "weightedAverageShsOutDil")]
    quarter_shares = min([c for c in counts if c], default=None)
    now_shares = cap / price if cap and price else None
    shares = [s for s in (now_shares, quarter_shares) if s]
    value = price * max(shares) if price and shares else None
    note = ""
    if now_shares and quarter_shares and max(now_shares, quarter_shares) > 1.2 * min(now_shares, quarter_shares):
        note = "share counts differ by more than 20%"
    price_date = date.fromtimestamp(q["timestamp"]).isoformat() if q.get("timestamp") else ""
    return value, price_date, quarter_end, note


# ---------------------------------------------------------------------------
# Filings
# ---------------------------------------------------------------------------

def plain(text):
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&#\d+;|&#x[0-9a-fA-F]+;|&nbsp;|&amp;|&[lr]dquo;|&[lr]squo;", " ", text)
    return re.sub(r"\s+", " ", text)


def filing_url(cik, acc):
    return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{acc}.txt"


def roles(cik, acc):
    """Who filed a deal form and which company it is about, from the filing's header."""
    head = sec(filing_url(cik, acc), as_json=False, limit=8000) or ""
    found = HEADER_ROLE.findall(head)
    return "; ".join(f"{a.title()}: {b.strip()}" for a, b in found) or "header not read"


def passages(text, terms):
    out, last = [], -1
    for m in terms.finditer(text):
        if m.start() < last:
            continue
        start, end = max(0, m.start() - CONTEXT), m.end() + CONTEXT
        out.append(("…" if start else "") + text[start:end].strip() + "…")
        last = end
        if len(out) == MAX_PASSAGES:
            break
    return out


def company_filings(cik, since):
    """The deal forms and the scanned 8-Ks and 6-Ks filed since a date, plus any download failures."""
    subs = sec(f"https://data.sec.gov/submissions/CIK{cik}.json")
    if not subs:
        return None
    f = subs["filings"]["recent"]
    forms, found, failed = [], [], []
    for i in range(len(f["form"])):
        when, form, items, acc = f["filingDate"][i], f["form"][i], f.get("items", [""] * len(f["form"]))[i], f["accessionNumber"][i]
        if when < since:
            continue
        forms.append(form)
        link = filing_url(cik, acc)
        if form in DEAL_FORMS:
            found.append({"date": when, "form": form, "items": "", "link": link, "passages": [], "acc": acc})
        elif form == "6-K" or (form == "8-K" and any(x in items for x in SCAN_ITEMS)):
            text = sec(link, as_json=False, limit=READ_6K if form == "6-K" else READ_8K)
            if text is None:
                failed.append(f"{form} {when}")
                continue
            text = plain(text)
            if form == "6-K":
                p = passages(text, TERMS_6K)
            else:
                p = []
                for item in [x for x in SCAN_ITEMS if x in items]:
                    i = text.find(f"Item {item}")
                    p += passages(text[i:i + SECTION] if i >= 0 else text[:SECTION], TERMS_8K)
                p = p[:MAX_PASSAGES]
            if p:
                found.append({"date": when, "form": form, "items": items, "link": link, "passages": p, "acc": acc})
    # Read the header of the earliest and latest filing of each deal form: who filed it, and about whom.
    for form in {x["form"] for x in found if x["form"] in DEAL_FORMS}:
        same = sorted([x for x in found if x["form"] == form], key=lambda x: x["date"])
        for x in {id(same[0]): same[0], id(same[-1]): same[-1]}.values():
            x["roles"] = roles(cik, x["acc"])
    return {"filings": len(forms), "found": sorted(found, key=lambda x: x["date"]), "failed": failed}


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def money(v):
    if v is None:
        return "n/a"
    for div, unit in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if abs(v) >= div:
            return f"${v / div:,.2f}{unit}"
    return f"${v:,.0f}"


def evidence_file(symbol, name, value, price_date, quarter_end, note, since, res):
    deal = [x for x in res["found"] if x["form"] in DEAL_FORMS]
    scanned = [x for x in res["found"] if x["form"] not in DEAL_FORMS]
    lines = [f"# {symbol}" + (f": {name}" if name else ""), "",
             f"Value: {money(value)} (price as of {price_date or 'n/a'}) · Latest quarter ended: {quarter_end or 'n/a'}"
             f" · Filings searched: {since} to {date.today().isoformat()}"]
    if note:
        lines += ["", f"Note: {note}; the value may be wrong."]
    if res["failed"]:
        lines += ["", "Could not download: " + ", ".join(res["failed"])]
    if deal:
        lines += ["", "## Deal filings", "", "| Date | Form | Filed by / about | Link |", "|---|---|---|---|"]
        lines += [f"| {x['date']} | {x['form']} | {x.get('roles', '')} | {x['link']} |" for x in deal]
    if scanned:
        lines += ["", "## Passages with deal language"]
        for x in scanned:
            lines += ["", f"### {x['form']} {x['date']}" + (f" (items {x['items']})" if x["items"] else ""), x["link"]]
            lines += [f"> {p}" for p in x["passages"]]
    return "\n".join(lines) + "\n"


def main():
    args = sys.argv[1:]
    out_dir = OUT
    if "--out" in args:
        i = args.index("--out")
        out_dir = args[i + 1]
        del args[i:i + 2]
    if not API_KEY:
        print("FMP_API_KEY is not set.")
        sys.exit(1)
    path = os.path.join(out_dir, "investable_ai_companies.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8", newline=""))) if os.path.exists(path) else []
    if not rows and not args:
        print("No investable_ai_companies.csv in the output folder.")
        sys.exit(1)
    by_symbol = {r["symbol"]: r for r in rows}
    symbols = [a.strip().upper() for a in args] or [r["symbol"] for r in rows]
    step_dir = os.path.join(out_dir, STEP)
    os.makedirs(step_dir, exist_ok=True)
    since = (date.today() - timedelta(days=LOOKBACK_DAYS)).isoformat()
    tickers = sec("https://www.sec.gov/files/company_tickers.json") or {}
    ciks = {v["ticker"]: str(v["cik_str"]).zfill(10) for v in tickers.values()}
    if not ciks:
        print("Could not read SEC's ticker list.")
        sys.exit(1)
    summary = []
    print(f"{len(symbols)} companies, filings since {since}")
    for symbol in symbols:
        r = by_symbol.get(symbol, {})
        try:
            value, price_date, quarter_end, note = value_and_quarter(symbol)
            res = company_filings(ciks[symbol], since) if symbol in ciks else None
        except Exception as e:
            print(f"{symbol}: FAILED, {type(e).__name__}: {e}")
            continue
        no_sec = res is None or res["filings"] == 0
        flagged = bool(res and res["found"])
        if flagged:
            with open(os.path.join(step_dir, f"{symbol}_deal_sources.md"), "w", encoding="utf-8") as fh:
                fh.write(evidence_file(symbol, r.get("company_name", ""), value, price_date, quarter_end, note, since, res))
        deal_forms = sorted({x["form"] for x in res["found"] if x["form"] in DEAL_FORMS}) if res else []
        summary.append({
            "symbol": symbol, "company_name": r.get("company_name", ""), "industry": r.get("industry", ""),
            "to_read": "yes" if flagged or no_sec else "no",
            "sec_filings": "no" if no_sec else "yes",
            "flagged": "yes" if flagged else "no",
            "deal_forms": " ".join(deal_forms),
            "filings_with_deal_language": sum(1 for x in res["found"] if x["form"] not in DEAL_FORMS) if res else 0,
            "download_failures": len(res["failed"]) if res else 0,
            "value_usd": round(value) if value else "", "price_date": price_date,
            "latest_quarter_end": quarter_end, "value_note": note})
        status = "no SEC filings" if no_sec else ("flagged" if flagged else "nothing found")
        print(f"{symbol}: {status}" + (f", {len(res['failed'])} downloads failed" if res and res["failed"] else ""))
    if not args:
        with open(os.path.join(step_dir, "deal_sources_summary.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(summary[0]))
            w.writeheader()
            w.writerows(summary)
        n_flag = sum(s["flagged"] == "yes" for s in summary)
        n_none = sum(s["sec_filings"] == "no" for s in summary)
        print(f"{len(summary)} checked | {n_flag} flagged | {n_none} with no SEC filings | "
              f"{sum(s['to_read'] == 'yes' for s in summary)} to read")


if __name__ == "__main__":
    main()
