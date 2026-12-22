#!/usr/bin/env python3
"""
Potential growth sources: the figures and filing passages the potential growth read works from, one file per company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/potential_growth_sources.py" [--out DIR]
        Every company in confirmed_ai_companies.csv at the top of the output folder. Also writes
        potential_growth_read_batches.md: every company, in industry order, in batches of BATCH_SIZE.
    python3 "AI Watchlist 2.0/potential_growth_sources.py" SYMBOL [SYMBOL ...] [--out DIR]
        Only these companies; the batches file is left as it is.

Writes to part3_growth/12_potential_growth_sources/ in the output folder: {SYMBOL}_potential_growth_sources.md,
with the company's sub-sectors and a legend, then 1. Size (sales TTM and market cap), 2. Investment (capex, D&A and R&D, for 5 fiscal years,
TTM and the last 8 quarters), 3. Filing passages.
Figures come from FMP's income statements, cash flow statements and company profile.
A company whose latest two periods are more than 120 days apart reports half-yearly: its periods are half-years.
A quarterly cash flow row identical to a fiscal-year row is FMP filling the quarter with the year: its figures show as n/a.
If FMP's latest fiscal year ends more than 15 months before the latest quarter, annual figures are left out, with a note.
Filing passages: fetches the latest annual report (10-K, 20-F or 40-F, with a 40-F's exhibits) and latest 10-Q from SEC EDGAR
(either one alone is enough; filings older than two years are ignored) and runs three searches: contracted
demand, AI investments and customer concentration. Each filing's passages are in document order, every passage tagged.
A company with none of these filings gets the No SEC filings flag.
Needs the FMP_API_KEY environment variable. Default output folder: AI Watchlist 2.0/output.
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

import requests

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
            base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{d['accessionNumber'].replace('-', '')}"
            html = sec_get(f"{base}/{d['primaryDocument']}")
            if d["form"] == "40-F":
                # A 40-F's main document is a cover form; the annual report is in its exhibits.
                for it in sec_get(f"{base}/index.json", as_json=True)["directory"]["item"]:
                    n = it["name"]
                    if (n != d["primaryDocument"] and n.lower().endswith((".htm", ".html"))
                            and "index" not in n.lower() and not re.fullmatch(r"R\d+\.htm", n)):
                        html += "\n" + sec_get(f"{base}/{n}")
            out.append((d["form"], d["filingDate"], d["reportDate"] or "", html))
    return out



# ---------------------------------------------------------------------------
# FMP figures
# ---------------------------------------------------------------------------

BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
DELAY = 0.25          # seconds between FMP requests
RETRIES = 3
YEARS = 5             # fiscal years shown
QUARTERS_SHOWN = 8    # quarters in each quarterly table
BATCH_SIZE = 10       # companies per potential growth read session
STALE = 456           # days (15 months); a latest fiscal year ending longer before the latest quarter is out of date

LEGEND = """## Legend
- **Amounts:** in the company's reporting currency, shown in the header; market cap is in the currency shown beside it. T = trillions, B = billions, M = millions.
- **Periods:** each is labeled by the month it ends. FY = the company's fiscal year.
- **Half-yearly reporters:** a company that reports every six months has half-years in place of quarters, and its TTM is the last two half-years. The header says so.
- **TTM:** the last four reported quarters together.
- **Market cap:** share price × shares outstanding, on the date shown.
- **Capex:** cash spent on property, plant and equipment. Equipment acquired through finance leases is not included, so capex can understate investment for companies that lease their equipment.
- **Capex % of sales:** capex ÷ sales × 100
- **D&A:** depreciation and amortization: the charge for the wear of physical assets and the write-down of intangible assets, including those that came with acquisitions.
- **Capex / D&A:** capex ÷ D&A. Acquisitions raise D&A through the amortization of acquired intangibles, which lowers this ratio; capex % of sales is then the cleaner measure.
- **R&D:** research and development expense.
- **R&D % of sales:** R&D ÷ sales × 100
- **Annual and quarterly figures:** they come from separate FMP statements and do not always add up. A company can restate a year after reporting its quarters, and FMP's data has errors. Small gaps are normal; a sharp gap means one of the figures is wrong.
- **n/a:** the figure is not available, or a period is missing from FMP's data. FMP shows a figure the company does not report separately, such as R&D, as zero; it is shown here as n/a."""


def get(endpoint, symbol, **params):
    query = "".join(f"&{k}={v}" for k, v in params.items())
    url = f"{BASE}/{endpoint}?symbol={requests.utils.quote(symbol)}{query}&apikey={API_KEY}"
    for attempt in range(RETRIES):
        time.sleep(DELAY)
        try:
            r = requests.get(url, timeout=60)
            if r.status_code == 429:
                time.sleep(5 * (attempt + 1))
                continue
            if r.status_code != 200:
                return None
            return r.json()
        except requests.exceptions.RequestException:
            time.sleep(2 * (attempt + 1))
    return None


def rows_of(data):
    rows = [r for r in data if isinstance(r, dict) and r.get("date")] if isinstance(data, list) else []
    return sorted(rows, key=lambda r: r["date"], reverse=True)


def num(v):
    try:
        return None if v is None else float(v)
    except (TypeError, ValueError):
        return None


def days(newer, older):
    return (date.fromisoformat(newer["date"][:10]) - date.fromisoformat(older["date"][:10])).days


def month(d):
    return date.fromisoformat(d[:10]).strftime("%b %Y")


def amount(v):
    if v is None:
        return "n/a"
    if abs(v) < 5e3:
        return "0"
    for div, unit in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if abs(v) >= div:
            return f"{v / div:,.2f}{unit}".replace("-", "−")
    return f"{v / 1e6:,.2f}M".replace("-", "−")


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def flip(v):
    return None if v is None else -v


def by_date(rows):
    return {r["date"][:10]: r for r in rows}


def ttm_matches(rows, inc_q, n):
    """True if rows hold the same n periods as the income statements."""
    return len(rows) >= n and [r["date"][:10] for r in rows[:n]] == [r["date"][:10] for r in inc_q[:n]]


def unit_label(n):
    return "Half-yearly" if n == 2 else "Quarterly"

CF_KEYS = ["operatingCashFlow", "capitalExpenditure"]   # identical in a quarter and a fiscal year = FMP filled the quarter with the year


def drop_copies(q_rows, a_rows):
    """Quarterly cash flow rows identical to a fiscal-year row are dropped, so their figures show as n/a."""
    years = {tuple(r.get(k) for k in CF_KEYS) for r in a_rows}
    return [r for r in q_rows if not (all(r.get(k) for k in CF_KEYS) and tuple(r.get(k) for k in CF_KEYS) in years)]



def reported(v):
    """FMP shows a figure the company does not report as zero; treat it as missing."""
    return None if v is None or v == 0 else v


def ttm_sum(rows, key, n):
    vals = [reported(num(r.get(key))) for r in rows[:n]]
    return None if len(vals) < n or any(v is None for v in vals) else sum(vals)


def share(part, whole):
    return None if part is None or whole is None or whole <= 0 else part / whole * 100


def pct1(v):
    return "n/a" if v is None else f"{v:.1f}%"


def times(v):
    return "n/a" if v is None else f"{v:.1f}x"


def figures(inc, cf):
    """(sales, capex, D&A, R&D) for one period, from its income and cash flow statement rows."""
    sales = num(inc.get("revenue")) if inc else None
    rd = reported(num(inc.get("researchAndDevelopmentExpenses"))) if inc else None
    capex = flip(reported(num(cf.get("capitalExpenditure")))) if cf else None
    da = reported(num(cf.get("depreciationAndAmortization"))) if cf else None
    return sales, capex, da, rd


def investment_rows(cells):
    rows = [["Capex"], ["Capex % of sales"], ["D&A"], ["Capex / D&A"], ["R&D"], ["R&D % of sales"]]
    for sales, capex, da, rd in cells:
        rows[0].append(amount(capex))
        rows[1].append(pct1(share(capex, sales)))
        rows[2].append(amount(da))
        rows[3].append(times(capex / da if capex is not None and da else None))
        rows[4].append(amount(rd))
        rows[5].append(pct1(share(rd, sales)))
    return rows


def figure_sections(inc_q, inc_a, cf_q, cf_a, profile, n):
    cur = inc_q[0].get("reportedCurrency") or ""
    sales_ttm = ttm_sum(inc_q, "revenue", n)
    cap, cap_cur = num(profile.get("marketCap")), profile.get("currency") or ""
    out = ["## 1. Size", "",
           f"- Sales TTM (to {month(inc_q[0]['date'])}): {amount(sales_ttm)} {cur}".rstrip(),
           f"- Market cap ({date.today().strftime('%d %b %Y')}): {amount(cap)} {cap_cur}".rstrip(), ""]
    years = inc_a[:YEARS][::-1]
    cf_by = by_date(cf_a)
    annual = [figures(r, cf_by.get(r["date"][:10])) for r in years]
    cf_ok = ttm_matches(cf_q, inc_q, n)
    annual.append((sales_ttm,
                   flip(ttm_sum(cf_q, "capitalExpenditure", n)) if cf_ok else None,
                   ttm_sum(cf_q, "depreciationAndAmortization", n) if cf_ok else None,
                   ttm_sum(inc_q, "researchAndDevelopmentExpenses", n)))
    cols = [f"FY {month(r['date'])}" for r in years] + ["TTM"]
    out += ["## 2. Investment", "", "Annual figures", ""]
    out += table([""] + cols, investment_rows(annual))
    q = inc_q[:QUARTERS_SHOWN][::-1]
    cf_q_by = by_date(cf_q)
    quarterly = [figures(r, cf_q_by.get(r["date"][:10])) for r in q]
    out += ["", f"{unit_label(n)} figures", ""]
    out += table([""] + [month(r["date"]) for r in q], investment_rows(quarterly))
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
        r"(?<!acquired )\bbacklogs?\b|(remaining |unsatisfied )+performance obligations?|\bRU?POs?\b|performance obligations?,?[^.]{0,60}associated with commitments|book-to-bill|bookings|order intake"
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
    lines = ["## 3. Filing passages", "", f"Searches: {', '.join(names)}.", ""]
    for form, filed, period, html in docs:
        ps = passages(re.sub(r"\s+", " ", html_to_text(html)), names)
        words = sum(len(p.split()) for _, _, p in ps)
        lines += [f"### {form} (filed {filed}, period {period or 'unknown'}): {len(ps)} passages, {words:,} words", ""]
        for searches, terms, p in ps:
            lines += [f"[{form}, period ended {period or 'unknown'} | {'; '.join(searches)} | {'; '.join(terms)}] {p}", ""]
    return lines



def build(symbol, name, subsectors):
    inc_q = rows_of(get("income-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
    inc_a = rows_of(get("income-statement", symbol, period="annual", limit=YEARS))
    head = [f"# {symbol}" + (f": {name}" if name else ""), "", f"Sub-sectors: {subsectors or 'none'}", ""]
    if inc_q and inc_a:
        cf_q = rows_of(get("cash-flow-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
        cf_a = rows_of(get("cash-flow-statement", symbol, period="annual", limit=YEARS))
        profile = get("profile", symbol)
        profile = profile[0] if isinstance(profile, list) and profile and isinstance(profile[0], dict) else {}
        cf_q = drop_copies(cf_q, cf_a)
        gap = days(inc_q[0], inc_q[1]) if len(inc_q) > 1 else 0
        n, unit = (2, "half-year") if gap > 120 else (4, "quarter")
        stale_note = ""
        if days(inc_q[0], inc_a[0]) > STALE:
            stale_note = f"Annual figures left out: FMP's latest fiscal year ends {month(inc_a[0]['date'])}, more than 15 months before the latest {unit}."
            inc_a, cf_a = [], []
        cur = inc_q[0].get("reportedCurrency") or ""
        head.append(f"Currency: {cur or 'n/a'} · Latest {unit}: {month(inc_q[0]['date'])}")
        if n == 2:
            head += ["", "Reports half-yearly: periods are half-years, and TTM is the last two half-years."]
        if stale_note:
            head += ["", stale_note]
        body = figure_sections(inc_q, inc_a, cf_q, cf_a, profile, n)
    else:
        body = ["## 1. Size", "", "Not available from FMP.", "", "## 2. Investment", "", "Not available from FMP."]
    return "\n".join(head + ["", LEGEND, ""] + body + [""] + filing_section(symbol)) + "\n"


def write_batches(rows, step_dir):
    rows = sorted(rows, key=lambda r: (r["industry"], r["company_name"]))
    symbols = [r["symbol"] for r in rows]
    lines = [f"Batch {k // BATCH_SIZE + 1}: {', '.join(symbols[k:k + BATCH_SIZE])}"
             for k in range(0, len(symbols), BATCH_SIZE)]
    with open(os.path.join(step_dir, "potential_growth_read_batches.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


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
    path = os.path.join(out_dir, "confirmed_ai_companies.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8", newline=""))) if os.path.exists(path) else []
    names = {r["symbol"]: r["company_name"] for r in rows}
    subs = {r["symbol"]: r["subsectors"] for r in rows}
    step_dir = os.path.join(out_dir, STEP)
    os.makedirs(step_dir, exist_ok=True)
    if args:
        symbols = [a.strip().upper() for a in args]
    else:
        if not rows:
            print("No confirmed_ai_companies.csv in the output folder.")
            sys.exit(1)
        symbols = [r["symbol"] for r in rows]
        write_batches(rows, step_dir)
    print(f"{len(symbols)} companies")
    for symbol in symbols:
        try:
            text = build(symbol, names.get(symbol, ""), subs.get(symbol, ""))
        except Exception as e:
            print(f"{symbol}: FAILED, {type(e).__name__}: {e}")
            continue
        with open(os.path.join(step_dir, f"{symbol}_potential_growth_sources.md"), "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
