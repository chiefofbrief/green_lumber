#!/usr/bin/env python3
"""
Growth sources: the figures and filing passages the current growth read works from, one file per company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/growth_sources.py" [--out DIR]
        Every company in confirmed_ai_companies.csv at the top of the output folder. Also writes
        current_growth_read_batches.md and potential_growth_read_batches.md: every company, in industry order,
        in batches of BATCH_SIZE; the potential growth batches give each company's sub-sectors.
    python3 "AI Watchlist 2.0/growth_sources.py" SYMBOL [SYMBOL ...] [--out DIR]
        Only these companies; the batches file is left as it is.

Writes to part3_growth/10_growth_sources/ in the output folder: {SYMBOL}_growth_sources.md,
with a header (currency, latest period, sub-sectors, notes), a legend, then Sales and gross margin, Revenue breakdown
(from part2_confirmed_ai_companies/5_ai_role_sources/parts/{SYMBOL}_revenue.md), Acquisitions, Investment,
How growth is financed and Filing passages.
Figures come from FMP's income statements, cash flow statements and balance sheets.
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
STEP = os.path.join("part3_growth", "10_growth_sources")
REVENUE_PARTS = os.path.join("part2_confirmed_ai_companies", "5_ai_role_sources", "parts")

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
        r"(customers?|clients?|merchants?).{0,80}(accounted for|accounting for|represent(ed|ing|s)?|comprised?|made up|exceed(ed|ing)?|generated|amounted to).{0,60}(%|percent)"
        r"|(?-i:\bCustomer [A-H]\b)|top (10|ten) customers|customer concentration|largest customers?"),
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
# FMP figures
# ---------------------------------------------------------------------------

BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
DELAY = 0.25          # seconds between FMP requests
RETRIES = 3
PERIODS = 20          # quarters fetched: 3 trailing-year windows, each with its acceleration
YEARS = 6             # fiscal years fetched: 5 shown, plus the year before the first for its growth
QUARTERS_SHOWN = 8    # quarters in each quarterly table
BATCH_SIZE = 10       # companies per current growth read session
STALE = 456           # days (15 months); a latest fiscal year ending longer before the latest quarter is out of date

LEGEND = """## Legend
- **Amounts:** in the company's reporting currency, shown in the header. T = trillions, B = billions, M = millions.
- **Periods:** each is labeled by the month it ends. FY = the company's fiscal year.
- **Half-yearly reporters:** a company that reports every six months has half-years in place of quarters, and its TTM is the last two half-years. The header says so.
- **TTM:** the last four reported quarters.
  - Sales, gross margin, acquisitions, capex, D&A, R&D and free cash flow: those four quarters together.
  - Net cash and shares outstanding: the latest quarter's figure.
- **Growth:** how much sales rose or fell against an earlier period, in %.
  - Trailing-year: (sales of the 4 quarters ending that quarter ÷ sales of the 4 quarters before − 1) × 100
  - Quarterly: (the quarter's sales ÷ the same quarter's sales a year earlier − 1) × 100.
    Comparing with the same quarter cancels out seasonal swings.
  - Annual: (FY sales ÷ prior FY sales − 1) × 100
  - Annual, TTM column: (TTM sales ÷ sales of the 4 quarters before − 1) × 100
- **Accel:** how much the growth figure itself went up or down, in percentage points (pp).
  For example, growth of 20% followed by growth of 25% is an accel of +5pp.
  Positive means growth is speeding up; negative, slowing down.
  - Trailing-year: the window's growth − the growth of the window a year earlier
  - Quarterly: the quarter's growth − the previous quarter's growth
- **Gross margin:** gross profit ÷ sales × 100
- **Acquisitions:** cash spent buying businesses, net of the cash those businesses held, shown as a positive amount. A negative amount means more cash came in than went out.
- **Capex:** cash spent on property, plant and equipment. Equipment acquired through finance leases is not included, so capex can understate investment for companies that lease their equipment.
- **Capex % of sales:** capex ÷ sales × 100
- **D&A:** depreciation and amortization: the charge for the wear of physical assets and the write-down of intangible assets, including those that came with acquisitions.
- **Capex / D&A:** capex ÷ D&A. Acquisitions raise D&A through the amortization of acquired intangibles, which lowers this ratio; capex % of sales is then the cleaner measure.
- **R&D:** research and development expense.
- **R&D % of sales:** R&D ÷ sales × 100
- **Free cash flow:** operating cash flow − capital spending
- **Net cash:** cash + short-term investments − total debt
  - Total debt includes lease liabilities.
  - Negative means net debt.
- **Shares outstanding:** diluted weighted-average shares.
  - Share change: (shares ÷ shares a year earlier − 1) × 100. For a fiscal year, against the fiscal year before; for a quarter, and in the TTM column, against the same quarter a year earlier.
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


def total(rows, key, n):
    """Sum of key over the first n rows; None if fewer than n rows or any value is missing."""
    if len(rows) < n:
        return None
    vals = [num(r.get(key)) for r in rows[:n]]
    return None if any(v is None for v in vals) else sum(vals)


def growth(cur, prev):
    if cur is None or prev is None or prev <= 0:
        return None
    return (cur / prev - 1) * 100


def margin(gp, rev):
    if gp is None or rev is None or rev <= 0:
        return None
    return gp / rev * 100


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


def pct(v):
    return "n/a" if v is None else "0.0%" if abs(v) < 0.05 else f"{v:+.1f}%".replace("-", "−")


def pp(v):
    return "n/a" if v is None else "0.0pp" if abs(v) < 0.05 else f"{v:+.1f}pp".replace("-", "−")


def plain_pct(v):
    return "n/a" if v is None else f"{v:.0f}%".replace("-", "−")


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out
def sales_section(inc_q, inc_a, n, unit, shift):
    rev = [num(r.get("revenue")) for r in inc_q]
    gp = [num(r.get("grossProfit")) for r in inc_q]
    out = ["## Sales and gross margin", ""]

    def ttm(s):
        part = rev[s:s + n]
        return None if len(part) < n or any(v is None for v in part) else sum(part)

    def ttm_growth(s):
        """Growth of the window starting at s against the window before it, if no period is missing."""
        if s + 2 * n > len(rev) or not all(shift(inc_q, k, 1) for k in range(s, s + 2 * n - 1)):
            return None
        return growth(ttm(s), ttm(s + n))

    windows = []
    for s in (0, n, 2 * n):
        if s + 2 * n > len(rev):
            break
        g, before = ttm_growth(s), ttm_growth(s + n)
        accel = g - before if g is not None and before is not None else None
        windows.append([f"TTM to {month(inc_q[s]['date'])}", pct(g), pp(accel)])
    out += ["Trailing-year growth", ""]
    out += table(["Window", "Growth", "Accel"], windows) if windows else [f"Not enough {unit}s."]
    out.append("")

    def yoy(i):
        return growth(rev[i], rev[i + n]) if shift(inc_q, i, n) else None

    periods = []
    for i in range(QUARTERS_SHOWN):
        if i + n >= len(rev):
            break
        g, before = yoy(i), yoy(i + 1)
        accel = g - before if g is not None and before is not None else None
        periods.append([month(inc_q[i]["date"]), amount(rev[i]), pct(g), pp(accel), plain_pct(margin(gp[i], rev[i]))])
    out += [f"{unit.capitalize()}ly growth", ""]
    out += table([unit.capitalize(), "Sales", "Growth", "Accel", "Gross margin"], periods) if periods else [f"Not enough {unit}s."]
    out.append("")

    years = inc_a[:5][::-1]
    cols = [f"FY {month(r['date'])}" for r in years] + ["TTM"]
    sales_row, growth_row, margin_row = ["Sales"], ["Growth"], ["Gross margin"]
    for r in years:
        i = inc_a.index(r)
        prev = num(inc_a[i + 1].get("revenue")) if shift(inc_a, i, 1) else None
        sales_row.append(amount(num(r.get("revenue"))))
        growth_row.append(pct(growth(num(r.get("revenue")), prev)))
        margin_row.append(plain_pct(margin(num(r.get("grossProfit")), num(r.get("revenue")))))
    sales_row.append(amount(ttm(0)))
    growth_row.append(pct(ttm_growth(0)))
    gp_ttm = None if len(gp) < n or any(v is None for v in gp[:n]) else sum(gp[:n])
    margin_row.append(plain_pct(margin(gp_ttm, ttm(0))))
    out += ["Annual sales and gross margin", ""]
    out += table([""] + cols, [sales_row, growth_row, margin_row])
    return out, cols


def flip(v):
    return None if v is None else -v


def by_date(rows):
    return {r["date"][:10]: r for r in rows}


def annual_cells(years, other, key, fmt):
    """One cell per fiscal year in years, taken from the statement row with the same end date."""
    rows = by_date(other)
    return [fmt(num(rows[r["date"][:10]].get(key))) if r["date"][:10] in rows else "n/a" for r in years]


def ttm_matches(rows, inc_q, n):
    """True if rows hold the same n periods as the income statements."""
    return len(rows) >= n and [r["date"][:10] for r in rows[:n]] == [r["date"][:10] for r in inc_q[:n]]


def quarter_columns(inc_q):
    """Labels and end dates of the latest QUARTERS_SHOWN periods, oldest first."""
    rows = inc_q[:QUARTERS_SHOWN][::-1]
    return [month(r["date"]) for r in rows], [r["date"][:10] for r in rows]


def unit_label(n):
    return "Half-yearly" if n == 2 else "Quarterly"

CF_KEYS = ["operatingCashFlow", "capitalExpenditure"]   # identical in a quarter and a fiscal year = FMP filled the quarter with the year


def drop_copies(q_rows, a_rows):
    """Quarterly cash flow rows identical to a fiscal-year row are dropped, so their figures show as n/a."""
    years = {tuple(r.get(k) for k in CF_KEYS) for r in a_rows}
    return [r for r in q_rows if not (all(r.get(k) for k in CF_KEYS) and tuple(r.get(k) for k in CF_KEYS) in years)]


def revenue_section(revenue_md):
    lines = revenue_md.strip().split("\n") if revenue_md else []
    if lines and lines[0].startswith("## Revenue breakdown"):
        lines = lines[1:]
    return ["## Revenue breakdown"] + (lines if lines else ["", "Not available."])


def acquisitions_section(inc_a, cf_a, cf_q, inc_q, n, cols):
    years = inc_a[:5][::-1]
    acq = ["Acquisitions"] + annual_cells(years, cf_a, "acquisitionsNet", lambda v: amount(flip(v)))
    acq.append(amount(flip(total(cf_q, "acquisitionsNet", n))) if ttm_matches(cf_q, inc_q, n) else "n/a")
    out = ["## Acquisitions", "", "Annual acquisitions", ""]
    out += table([""] + cols, [acq])
    q_cols, q_rows = quarter_columns(inc_q)
    cf = by_date(cf_q)
    out += ["", f"{unit_label(n)} acquisitions", ""]
    out += table([""] + q_cols, [["Acquisitions"] + [amount(flip(num(cf[d].get("acquisitionsNet")))) if d in cf else "n/a"
                                                     for d in q_rows]])
    return out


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


def investment_section(inc_q, inc_a, cf_q, cf_a, n, cols):
    years = inc_a[:5][::-1]
    cf_by = by_date(cf_a)
    annual = [figures(r, cf_by.get(r["date"][:10])) for r in years]
    cf_ok = ttm_matches(cf_q, inc_q, n)
    annual.append((ttm_sum(inc_q, "revenue", n),
                   flip(ttm_sum(cf_q, "capitalExpenditure", n)) if cf_ok else None,
                   ttm_sum(cf_q, "depreciationAndAmortization", n) if cf_ok else None,
                   ttm_sum(inc_q, "researchAndDevelopmentExpenses", n)))
    out = ["## Investment", "", "Annual figures", ""]
    out += table([""] + cols, investment_rows(annual))
    q = inc_q[:QUARTERS_SHOWN][::-1]
    cf_q_by = by_date(cf_q)
    quarterly = [figures(r, cf_q_by.get(r["date"][:10])) for r in q]
    out += ["", f"{unit_label(n)} figures", ""]
    out += table([""] + [month(r["date"]) for r in q], investment_rows(quarterly))
    return out


def financing_section(inc_a, cf_a, bal_a, inc_q, cf_q, bal_q, n, cols, shift):
    def net_cash(b):
        cash, debt = num(b.get("cashAndShortTermInvestments")), num(b.get("totalDebt"))
        return None if cash is None or debt is None else cash - debt

    years = inc_a[:5][::-1]
    fcf = ["Free cash flow"] + annual_cells(years, cf_a, "freeCashFlow", amount)
    fcf.append(amount(total(cf_q, "freeCashFlow", n)) if ttm_matches(cf_q, inc_q, n) else "n/a")
    balances = by_date(bal_a)
    cash = ["Net cash (−: net debt)"] + [amount(net_cash(balances[r["date"][:10]])) if r["date"][:10] in balances
                                         else "n/a" for r in years]
    cash.append(amount(net_cash(bal_q[0])) if ttm_matches(bal_q, inc_q, 1) else "n/a")
    shares, change = ["Shares outstanding"], ["Share change"]
    for r in years:
        i = inc_a.index(r)
        now = num(r.get("weightedAverageShsOutDil"))
        before = num(inc_a[i + 1].get("weightedAverageShsOutDil")) if shift(inc_a, i, 1) else None
        shares.append(amount(now))
        change.append(pct(growth(now, before)))
    now = num(inc_q[0].get("weightedAverageShsOutDil"))
    before = num(inc_q[n].get("weightedAverageShsOutDil")) if shift(inc_q, 0, n) else None
    shares.append(amount(now))
    change.append(pct(growth(now, before)))
    out = ["## How growth is financed", "", "Annual figures", ""]
    out += table([""] + cols, [fcf, cash, shares, change])
    q_cols, q_rows = quarter_columns(inc_q)
    cf, bal = by_date(cf_q), by_date(bal_q)
    q_fcf = ["Free cash flow"] + [amount(num(cf[d].get("freeCashFlow"))) if d in cf else "n/a" for d in q_rows]
    q_cash = ["Net cash (−: net debt)"] + [amount(net_cash(bal[d])) if d in bal else "n/a" for d in q_rows]
    q_shares, q_change = ["Shares outstanding"], ["Share change"]
    for d in q_rows:
        i = next(k for k, r in enumerate(inc_q) if r["date"][:10] == d)
        now = num(inc_q[i].get("weightedAverageShsOutDil"))
        before = num(inc_q[i + n].get("weightedAverageShsOutDil")) if shift(inc_q, i, n) else None
        q_shares.append(amount(now))
        q_change.append(pct(growth(now, before)))
    out += ["", f"{unit_label(n)} figures", ""]
    out += table([""] + q_cols, [q_fcf, q_cash, q_shares, q_change])
    return out


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def filing_section(docs):
    if not docs:
        return ["## Filing passages", "", "None: the company has no SEC filings."]
    names = list(SEARCHES)
    lines = ["## Filing passages", "", f"Searches: {', '.join(names)}.", ""]
    for form, filed, period, html in docs:
        ps = passages(re.sub(r"\s+", " ", html_to_text(html)), names)
        words = sum(len(p.split()) for _, _, p in ps)
        lines += [f"### {form} (filed {filed}, period {period or 'unknown'}): {len(ps)} passages, {words:,} words", ""]
        for searches, terms, p in ps:
            lines += [f"[{form}, period ended {period or 'unknown'} | {'; '.join(searches)} | {'; '.join(terms)}] {p}", ""]
    return lines


def build(symbol, name, subsectors, out_dir):
    inc_q = rows_of(get("income-statement", symbol, period="quarter", limit=PERIODS))
    inc_a = rows_of(get("income-statement", symbol, period="annual", limit=YEARS))
    if not inc_q or not inc_a:
        return None, "no income statements"
    cf_a = rows_of(get("cash-flow-statement", symbol, period="annual", limit=YEARS))
    cf_q = rows_of(get("cash-flow-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
    bal_a = rows_of(get("balance-sheet-statement", symbol, period="annual", limit=YEARS))
    bal_q = rows_of(get("balance-sheet-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
    cf_q = drop_copies(cf_q, cf_a)
    gap = days(inc_q[0], inc_q[1]) if len(inc_q) > 1 else 0
    n, unit = (2, "half-year") if gap > 120 else (4, "quarter")
    stale_note = ""
    if days(inc_q[0], inc_a[0]) > STALE:
        stale_note = f"Annual figures left out: FMP's latest fiscal year ends {month(inc_a[0]['date'])}, more than 15 months before the latest {unit}."
        inc_a, cf_a, bal_a = [], [], []

    def shift(rows, i, k):
        """True if rows[i + k] ends about k periods before rows[i] (no missing period in between)."""
        if i + k >= len(rows):
            return False
        expected = k * (365 / n if rows is not inc_a else 365)
        return abs(days(rows[i], rows[i + k]) - expected) <= 45

    cur = inc_q[0].get("reportedCurrency") or ""
    sales, cols = sales_section(inc_q, inc_a, n, unit, shift)
    revenue_path = os.path.join(out_dir, REVENUE_PARTS, f"{symbol}_revenue.md")
    revenue_md = open(revenue_path, encoding="utf-8").read() if os.path.exists(revenue_path) else ""
    docs = fetch_filings(symbol)

    head = [f"# {symbol}" + (f": {name}" if name else ""), ""]
    head.append(f"Currency: {cur or 'n/a'} · Latest {unit}: {month(inc_q[0]['date'])}")
    head += ["", f"Sub-sectors: {subsectors or 'none'}"]
    if n == 2:
        head += ["", "Reports half-yearly: periods are half-years, and TTM is the last two half-years."]
    if stale_note:
        head += ["", stale_note]
    if not docs:
        head += ["", NO_FILINGS]
    sections = [sales, revenue_section(revenue_md), acquisitions_section(inc_a, cf_a, cf_q, inc_q, n, cols),
                investment_section(inc_q, inc_a, cf_q, cf_a, n, cols),
                financing_section(inc_a, cf_a, bal_a, inc_q, cf_q, bal_q, n, cols, shift), filing_section(docs)]
    body = []
    for s in sections:
        body += [""] + s
    return "\n".join(head + ["", LEGEND] + body) + "\n", None


def write_batches(rows, step_dir):
    rows = sorted(rows, key=lambda r: (r["industry"], r["company_name"]))
    groups = [rows[k:k + BATCH_SIZE] for k in range(0, len(rows), BATCH_SIZE)]
    current = [f"Batch {i + 1}: " + ", ".join(r["symbol"] for r in g) for i, g in enumerate(groups)]
    potential = [f"Batch {i + 1}: " + ", ".join(f"{r['symbol']} ({r['subsectors'] or 'none'})" for r in g)
                 for i, g in enumerate(groups)]
    for name, lines in (("current_growth_read_batches.md", current), ("potential_growth_read_batches.md", potential)):
        with open(os.path.join(step_dir, name), "w", encoding="utf-8") as fh:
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
            text, problem = build(symbol, names.get(symbol, ""), subs.get(symbol, ""), out_dir)
        except Exception as e:
            text, problem = None, f"{type(e).__name__}: {e}"
        if problem:
            print(f"{symbol}: FAILED, {problem}")
            continue
        with open(os.path.join(step_dir, f"{symbol}_growth_sources.md"), "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
