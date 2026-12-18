#!/usr/bin/env python3
"""
Potential growth sources: the material the potential growth read works from, one file per company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/potential_growth_sources.py" SYMBOL [SYMBOL ...] [--out DIR]

Writes to part3_growth/12_potential_growth_sources/ in the output folder: {SYMBOL}_potential_growth_sources.md.
For each company: fetches its latest annual report (10-K, 20-F or 40-F) and latest 10-Q from SEC EDGAR
(either one alone is enough; filings older than two years are ignored) and runs three searches: contracted
demand, AI investments and customer concentration. Each filing's passages are in document order, every passage tagged.
A company with none of these filings gets the No SEC filings flag.
Default output folder: AI Watchlist 2.0/output.
"""

import csv
import json
import os
import re
import sys
import time
import urllib.request
from datetime import date, timedelta
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
STEP = os.path.join("part3_growth", "12_potential_growth_sources")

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


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self._skip = [], False

    def handle_starttag(self, tag, attrs):
        if tag.lower() in ("script", "style"):
            self._skip = True

    def handle_endtag(self, tag):
        if tag.lower() in ("script", "style"):
            self._skip = False

    def handle_data(self, data):
        if not self._skip and data.strip():
            self.parts.append(data.strip())


def html_to_text(html):
    p = _TextExtractor()
    try:
        p.feed(re.sub(r"</?(ix|xbrli):[^>]*>", "", html))
    except Exception:
        pass
    return "\n".join(p.parts)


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
# Searches
# ---------------------------------------------------------------------------

WINDOW = 200   # characters kept on each side of a match
CAP = 2000     # max characters per passage
SNAP = 600     # max characters a passage is widened to reach a sentence boundary

SHORT = r"(shortages?|lead times?|supply constraints?)"
PRODUCTS = r"(memory|HBM|DRAM|NAND|wafers?|packaging|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data ?cent)"
AI_WORDS = r"(\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|\bracks?\b|networking|\bcompute\b|\bservers?\b)"

SEARCHES = {
    "Contracted demand": (
        r"(?<!acquired )\bbacklogs?\b|remaining performance obligations?|\bRPOs?\b|book-to-bill|bookings|order intake"
        r"|non-cancel(l)?able (customer )?(orders?|backlog|commitments?)"
        r"|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?|design wins?"
        r"|power purchase agreements?|\bPPAs?\b"
        r"|customer (cash )?deposits|customer advances?|advances? from customers|advance payments?"
        r"|sold out|on allocation|supply[- ]constrained|capacity[- ]constrained|extended lead times?"
        rf"|{SHORT}.{{0,100}}{PRODUCTS}|{PRODUCTS}.{{0,100}}{SHORT}"),
    "AI investments": (
        r"(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)"
        r"|capacity (expansion|addition|investment)s?|new (facility|facilities|plant|factory|campus|fab)s?"
        r"|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield"
        r"|purchase (commitments?|obligations?).{0,80}(\$|billion|million)"
        rf"|joint ventures?.{{0,100}}{AI_WORDS}|{AI_WORDS}.{{0,100}}joint ventures?"
        rf"|(acquisitions?|acquired|acquire).{{0,100}}{AI_WORDS}|{AI_WORDS}.{{0,100}}(acquisitions?|acquired|acquire)"),
    "Customer concentration": (
        r"customers?.{0,80}(accounted for|represented).{0,60}(%|percent)|top (10|ten) customers"
        r"|customer concentration|largest customers?"),
}


def term(match):
    """A matched term as the tag shows it: lower case, no brackets, bars or semicolons, at most 40 characters."""
    t = re.sub(r"\s+", " ", match.lower()).strip()
    for ch in "[]|;":
        t = t.replace(ch, "")
    return t[:40]


def passages(t, names):
    """[(searches, terms, passage)] for one filing, in document order."""
    hits = []
    for name in names:
        for m in re.finditer(SEARCHES[name], t, re.I):
            s, e = max(0, m.start() - WINDOW), min(len(t), m.end() + WINDOW)
            # Widen to whole sentences, unless the sentence boundary is more than SNAP characters away.
            sb = t.rfind(". ", 0, s)
            if sb >= 0 and s - sb <= SNAP:
                s = sb + 2
            elif t.find(" ", s) >= 0:
                s = t.find(" ", s) + 1
            se = t.find(". ", e)
            if 0 <= se and se - e <= SNAP:
                e = se + 1
            elif t.rfind(" ", s, e) > s:
                e = t.rfind(" ", s, e)
            hits.append((s, e, name, term(m.group(0))))
    hits.sort()
    regions = []
    for h in hits:
        if regions and h[0] <= regions[-1][1]:
            regions[-1][1] = max(regions[-1][1], h[1])
            regions[-1][2].append(h)
        else:
            regions.append([h[0], h[1], [h]])
    out = []
    for a, b, hs in regions:
        while a < b:
            e = min(b, a + CAP)
            if e < b:
                dot = t.rfind(". ", a, e)
                e = dot + 1 if dot > a + CAP // 2 else (t.rfind(" ", a, e) if t.rfind(" ", a, e) > a else e)
            inside = [h for h in hs if h[0] < e and h[1] > a]
            searches = [n for n in SEARCHES if any(h[2] == n for h in inside)]
            terms = list(dict.fromkeys(h[3] for h in inside if h[3]))[:8]
            out.append((searches, terms, t[a:e].strip()))
            a = e
    return out

# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def filing_section(symbol):
    docs = fetch_filings(symbol)
    if not docs:
        return [NO_FILINGS]
    names = list(SEARCHES)
    lines = ["## Filing passages", "", f"Searches: {', '.join(names)}.", ""]
    for form, filed, period, html in docs:
        ps = passages(re.sub(r"\s+", " ", html_to_text(html)), names)
        words = sum(len(p.split()) for _, _, p in ps)
        lines += [f"### {form} (filed {filed}, period {period or 'unknown'}): {len(ps)} passages, {words:,} words", ""]
        for searches, terms, p in ps:
            lines += [f"[{form}, period ended {period or 'unknown'} | {'; '.join(searches)} | {'; '.join(terms)}] {p}", ""]
    return lines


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
    path = os.path.join(out_dir, "confirmed_ai_companies.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8", newline=""))) if os.path.exists(path) else []
    names = {r["symbol"]: r["company_name"] for r in rows}
    step_dir = os.path.join(out_dir, STEP)
    os.makedirs(step_dir, exist_ok=True)
    for symbol in [a.strip().upper() for a in args]:
        try:
            lines = [f"# {symbol}: {names.get(symbol, '')}", ""] + filing_section(symbol)
        except Exception as e:
            print(f"{symbol}: FAILED, {type(e).__name__}: {e}")
            continue
        with open(os.path.join(step_dir, f"{symbol}_potential_growth_sources.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
