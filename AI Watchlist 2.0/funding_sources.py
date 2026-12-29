#!/usr/bin/env python3
"""
Funding sources: the figures the funding read works from, one file per company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/funding_sources.py" [--out DIR]
        Every company in high_growth_ai_companies.csv at the top of the output folder. Also writes
        funding_read_batches.md: every company, in industry order, in batches of BATCH_SIZE.
    python3 "AI Watchlist 2.0/funding_sources.py" SYMBOL [SYMBOL ...] [--out DIR]
        Only these companies; the batches file is left as it is.

Writes to part4_funding_valuation/funding_sources/ in the output folder: {SYMBOL}_funding_sources.md,
with a header (currency, latest period, notes), a legend, then Sales and gross margin, Cash generation, Investment,
Balance sheet and funding, and Debt and runway.
Figures come from FMP's income statements, cash flow statements and balance sheets.
A company whose latest two periods are more than 120 days apart reports half-yearly: its periods are half-years.
A quarterly cash flow row identical to a fiscal-year row is FMP filling the quarter with the year: its figures show as n/a.
If FMP's latest fiscal year ends more than 15 months before the latest quarter, annual figures are left out, with a note.
Needs the FMP_API_KEY environment variable. Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import sys
import time
from datetime import date

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
STEP = os.path.join("part4_funding_valuation", "funding_sources")

BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
DELAY = 0.25          # seconds between FMP requests
RETRIES = 3
PERIODS = 12          # quarters fetched: 8 shown, plus 4 before them for their growth and share change
YEARS = 10            # fiscal years fetched: 10 for the gross margin history; the other tables show 5
YEARS_SHOWN = 5       # fiscal years in each annual table
QUARTERS_SHOWN = 8    # quarters in each quarterly table
BATCH_SIZE = 10       # companies per funding read session
STALE = 456           # days (15 months); a latest fiscal year ending longer before the latest quarter is out of date

LEGEND = """## Legend
- **Amounts:** in the company's reporting currency, shown in the header. T = trillions, B = billions, M = millions.
- **Periods:** each is labeled by the month it ends. FY = the company's fiscal year.
- **Half-yearly reporters:** a company that reports every six months has half-years in place of quarters, and its TTM is the last two half-years. The header says so.
- **TTM:** the last four reported quarters.
  - Sales, gross margin, cash flows, capex, D&A, SBC, acquisitions, stock issued and buybacks: those four quarters together.
  - Balance sheet items and shares outstanding: the latest quarter's figure.
- **Growth:** how much sales rose or fell against an earlier period, in %.
  - Quarterly: (the quarter's sales ÷ the same quarter's sales a year earlier − 1) × 100.
    Comparing with the same quarter cancels out seasonal swings.
  - Annual: (FY sales ÷ prior FY sales − 1) × 100
  - Annual, TTM column: (TTM sales ÷ sales of the 4 quarters before − 1) × 100
- **Gross margin:** gross profit ÷ sales × 100
- **Gross margin vs 5-yr low:** TTM gross margin − the lowest gross margin of the last five fiscal years, in percentage points (pp). Where fewer than five years are available, the figure says how many it covers. Negative means today's margin is below every one of those years.
- **Operating cash flow (OCF):** the cash the business generates from its operations.
- **OCF margin:** OCF ÷ sales × 100
- **Free cash flow (FCF):** operating cash flow − capital spending
- **FCF margin:** FCF ÷ sales × 100
- **SBC:** stock-based compensation: pay to employees in shares instead of cash. It is added back to operating cash flow, so OCF and FCF do not show it as a cost. A negative figure is usually an FMP error, but can be genuine where a company reversed the expense on awards that were forfeited, or revalued awards paid in cash. Either way it doesn't show the company's normal stock pay, so compare it with the fiscal years.
- **SBC % of sales:** SBC ÷ sales × 100
- **FCF − SBC:** free cash flow minus stock-based compensation.
- **Capex:** cash spent on property, plant and equipment. Equipment acquired through finance leases is not included, so capex can understate investment for companies that lease their equipment.
- **Capex % of sales:** capex ÷ sales × 100
- **D&A:** depreciation and amortization: the charge for the wear of physical assets and the write-down of intangible assets, including those that came with acquisitions.
- **Capex / D&A:** capex ÷ D&A. Acquisitions raise D&A through the amortization of acquired intangibles, which lowers this ratio; capex % of sales is then the cleaner measure.
- **Acquisitions:** cash spent buying businesses, net of the cash those businesses held, shown as a positive amount. A negative amount means more cash came in than went out.
- **Cash:** cash and cash equivalents.
- **Short-term investments:** investments that can usually be turned into cash within a year, such as bonds and bills.
- **Total debt:** borrowings plus lease liabilities.
- **Net cash:** cash + short-term investments − total debt
  - Negative means net debt.
- **Deferred revenue:** payments received from customers before the revenue is recognized, current and non-current together.
- **Shares outstanding:** the smaller of basic and diluted weighted-average shares. Diluted shares swing with profit and loss and with convertible debt, so the smaller figure gives the steadier trend.
  - Share change: (shares ÷ shares a year earlier − 1) × 100. For a fiscal year, against the fiscal year before; for a quarter, and in the TTM column, against the same quarter a year earlier.
- **Stock issued:** cash received from issuing new shares, such as share sales and employees exercising stock options.
- **Buybacks:** cash spent buying back the company's own shares, shown as a positive amount.
- **Debt / OCF:** total debt ÷ OCF: how many years of operating cash flow would repay all the debt. For a fiscal year, the debt at its end over its OCF; in the TTM column, the latest quarter's debt over TTM OCF. Shown as n/a (OCF negative) where OCF is zero or negative.
- **Cash runway:** (cash + short-term investments) ÷ free cash outflow: how many years the cash would last at that rate. For a fiscal year, the cash at its end over its FCF; in the TTM column, the latest quarter's cash over TTM FCF. Shown as n/a (FCF positive) where FCF is zero or positive.
- **Annual and quarterly figures:** they come from separate FMP statements and do not always add up. A company can restate a year after reporting its quarters, and FMP's data has errors. Small gaps are normal; a sharp gap means one of the figures is wrong.
- **n/a:** the figure is not available, or a period is missing from FMP's data. FMP shows a figure the company does not report separately, such as SBC or deferred revenue, as zero; it is shown here as n/a."""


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


def reported(v):
    """FMP shows a figure the company does not report as zero; treat it as missing."""
    return None if v is None or v == 0 else v


def total(rows, key, n):
    """Sum of key over the first n rows; None if fewer than n rows or any value is missing."""
    if len(rows) < n:
        return None
    vals = [num(r.get(key)) for r in rows[:n]]
    return None if any(v is None for v in vals) else sum(vals)


def ttm_sum(rows, key, n):
    """Like total, but a zero (not reported) counts as missing."""
    vals = [reported(num(r.get(key))) for r in rows[:n]]
    return None if len(vals) < n or any(v is None for v in vals) else sum(vals)


def growth(cur, prev):
    if cur is None or prev is None or prev <= 0:
        return None
    return (cur / prev - 1) * 100


def share(part, whole):
    return None if part is None or whole is None or whole <= 0 else part / whole * 100


def flip(v):
    return None if v is None else -v


def minus(a, b):
    return None if a is None or b is None else a - b


def days(newer, older):
    return (date.fromisoformat(newer["date"][:10]) - date.fromisoformat(older["date"][:10])).days


def month(d):
    return date.fromisoformat(d[:10]).strftime("%b %Y")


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


# ---------------------------------------------------------------------------
# Formatting
# ---------------------------------------------------------------------------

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


def pct1(v):
    return "n/a" if v is None else f"{v:.1f}%".replace("-", "−")


def times(v):
    return "n/a" if v is None else f"{v:.1f}x"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------

class Company:
    """A company's statements, with its periods worked out."""

    def __init__(self, inc_q, inc_a, cf_q, cf_a, bal_q, bal_a, n):
        self.inc_q, self.inc_a, self.cf_q, self.cf_a, self.bal_q, self.bal_a, self.n = inc_q, inc_a, cf_q, cf_a, bal_q, bal_a, n
        self.years = inc_a[:YEARS_SHOWN][::-1]                       # fiscal years shown, oldest first
        self.cols = [f"FY {month(r['date'])}" for r in self.years] + ["TTM"]
        self.q_rows = [r["date"][:10] for r in inc_q[:QUARTERS_SHOWN][::-1]]   # quarters shown, oldest first
        self.q_cols = [month(d) for d in self.q_rows]
        self.cf_ok = ttm_matches(cf_q, inc_q, n)
        self.bal_ok = ttm_matches(bal_q, inc_q, 1)

    def shift(self, rows, i, k):
        """True if rows[i + k] ends about k periods before rows[i] (no missing period in between)."""
        if i + k >= len(rows):
            return False
        expected = k * (365 / self.n if rows is not self.inc_a else 365)
        return abs(days(rows[i], rows[i + k]) - expected) <= 45

    def q_index(self, d):
        return next(k for k, r in enumerate(self.inc_q) if r["date"][:10] == d)

    def ttm_sales(self):
        return total(self.inc_q, "revenue", self.n)

    def ttm_gross_margin(self):
        gp = total(self.inc_q, "grossProfit", self.n)
        return share(gp, self.ttm_sales())

    def annual(self, fn):
        """fn(income row, cash flow row, balance row) for each fiscal year shown."""
        cf, bal = by_date(self.cf_a), by_date(self.bal_a)
        return [fn(r, cf.get(r["date"][:10]), bal.get(r["date"][:10])) for r in self.years]

    def quarterly(self, fn):
        """fn(income row, cash flow row, balance row) for each quarter shown."""
        inc, cf, bal = by_date(self.inc_q), by_date(self.cf_q), by_date(self.bal_q)
        return [fn(inc.get(d), cf.get(d), bal.get(d)) for d in self.q_rows]

    def ttm_rows(self):
        """Summed TTM income and cash flow figures, and the latest balance sheet, in the same form as one period's rows."""
        n = self.n
        inc = {"revenue": self.ttm_sales(), "grossProfit": total(self.inc_q, "grossProfit", n)}
        cf = None
        if self.cf_ok:
            cf = {k: total(self.cf_q, k, n) for k in
                  ("operatingCashFlow", "freeCashFlow", "acquisitionsNet", "commonStockIssuance", "commonStockRepurchased")}
            for k in ("capitalExpenditure", "stockBasedCompensation", "depreciationAndAmortization"):
                cf[k] = ttm_sum(self.cf_q, k, n)
        bal = self.bal_q[0] if self.bal_ok else None
        return inc, cf, bal


def val(row, key, keep_zero=True):
    if not row:
        return None
    v = num(row.get(key))
    return v if keep_zero else reported(v)


def sales_section(c):
    out = ["## Sales and gross margin", ""]
    # Annual
    sales_row, growth_row, margin_row = ["Sales"], ["Growth"], ["Gross margin"]
    for r in c.years:
        i = c.inc_a.index(r)
        prev = num(c.inc_a[i + 1].get("revenue")) if c.shift(c.inc_a, i, 1) else None
        sales_row.append(amount(num(r.get("revenue"))))
        growth_row.append(pct(growth(num(r.get("revenue")), prev)))
        margin_row.append(plain_pct(share(num(r.get("grossProfit")), num(r.get("revenue")))))
    prior = None
    if 2 * c.n <= len(c.inc_q) and all(c.shift(c.inc_q, k, 1) for k in range(2 * c.n - 1)):
        prior = total(c.inc_q[c.n:], "revenue", c.n)
    sales_row.append(amount(c.ttm_sales()))
    growth_row.append(pct(growth(c.ttm_sales(), prior)))
    margin_row.append(plain_pct(c.ttm_gross_margin()))
    out += ["Annual figures", ""]
    out += table([""] + c.cols, [sales_row, growth_row, margin_row])
    # Quarterly
    q_sales, q_growth, q_margin = ["Sales"], ["Growth"], ["Gross margin"]
    for d in c.q_rows:
        i = c.q_index(d)
        r = c.inc_q[i]
        rev = num(r.get("revenue"))
        before = num(c.inc_q[i + c.n].get("revenue")) if c.shift(c.inc_q, i, c.n) else None
        q_sales.append(amount(rev))
        q_growth.append(pct(growth(rev, before)))
        q_margin.append(plain_pct(share(num(r.get("grossProfit")), rev)))
    out += ["", f"{unit_label(c.n)} figures", ""]
    out += table([""] + c.q_cols, [q_sales, q_growth, q_margin])
    # Ten-year gross margin and the 5-year low
    ten = c.inc_a[:YEARS][::-1]
    margins = [share(num(r.get("grossProfit")), num(r.get("revenue"))) for r in ten]
    out += ["", "Gross margin, last ten fiscal years", ""]
    out += table([""] + [f"FY {month(r['date'])}" for r in ten] + ["TTM"],
                 [["Gross margin"] + [plain_pct(m) for m in margins] + [plain_pct(c.ttm_gross_margin())]])
    last5 = [m for m in margins[-YEARS_SHOWN:] if m is not None]
    now = c.ttm_gross_margin()
    if now is not None and last5:
        covers = "" if len(last5) == YEARS_SHOWN else f" (covers {len(last5)} year{'s' if len(last5) != 1 else ''})"
        out += ["", f"Gross margin vs 5-yr low: {pp(now - min(last5))}{covers}"]
    else:
        out += ["", "Gross margin vs 5-yr low: n/a"]
    return out


def cash_rows(cells, with_sbc):
    """cells: (sales, ocf, fcf, sbc) per period."""
    rows = [["Operating cash flow"], ["OCF margin"], ["Free cash flow"], ["FCF margin"]]
    if with_sbc:
        rows += [["SBC"], ["SBC % of sales"], ["FCF − SBC"]]
    for sales, ocf, fcf, sbc in cells:
        rows[0].append(amount(ocf))
        rows[1].append(pct1(share(ocf, sales)))
        rows[2].append(amount(fcf))
        rows[3].append(pct1(share(fcf, sales)))
        if with_sbc:
            rows[4].append(amount(sbc))
            rows[5].append(pct1(share(sbc, sales)))
            rows[6].append(amount(minus(fcf, sbc)))
    return rows


def cash_cells(inc, cf, bal):
    return (val(inc, "revenue"), val(cf, "operatingCashFlow"), val(cf, "freeCashFlow"),
            val(cf, "stockBasedCompensation", keep_zero=False))


def cash_section(c):
    annual = c.annual(cash_cells) + [cash_cells(*c.ttm_rows())]
    out = ["## Cash generation", "", "Annual figures", ""]
    out += table([""] + c.cols, cash_rows(annual, with_sbc=True))
    out += ["", f"{unit_label(c.n)} figures", ""]
    out += table([""] + c.q_cols, cash_rows(c.quarterly(cash_cells), with_sbc=False))
    return out


def investment_rows(cells):
    """cells: (sales, capex, D&A, acquisitions) per period."""
    rows = [["Capex"], ["Capex % of sales"], ["D&A"], ["Capex / D&A"], ["Acquisitions"]]
    for sales, capex, da, acq in cells:
        rows[0].append(amount(capex))
        rows[1].append(pct1(share(capex, sales)))
        rows[2].append(amount(da))
        rows[3].append(times(capex / da if capex is not None and da else None))
        rows[4].append(amount(acq))
    return rows


def investment_cells(inc, cf, bal):
    return (val(inc, "revenue"), flip(val(cf, "capitalExpenditure", keep_zero=False)),
            val(cf, "depreciationAndAmortization", keep_zero=False), flip(val(cf, "acquisitionsNet")))


def investment_section(c):
    annual = c.annual(investment_cells) + [investment_cells(*c.ttm_rows())]
    out = ["## Investment", "", "Annual figures", ""]
    out += table([""] + c.cols, investment_rows(annual))
    out += ["", f"{unit_label(c.n)} figures", ""]
    out += table([""] + c.q_cols, investment_rows(c.quarterly(investment_cells)))
    return out


def deferred(bal):
    """Current and non-current deferred revenue together; None if neither is reported."""
    if not bal:
        return None
    parts = [reported(num(bal.get(k))) for k in ("deferredRevenue", "deferredRevenueNonCurrent")]
    parts = [p for p in parts if p is not None]
    return sum(parts) if parts else None


def shares_of(inc):
    """The smaller of basic and diluted weighted-average shares; FMP's zero means not reported.
    Diluted can never be below basic, so a lower diluted figure means FMP's basic figure is wrong."""
    counts = [reported(num(inc.get(k))) for k in ("weightedAverageShsOut", "weightedAverageShsOutDil")]
    return min([s for s in counts if s], default=None)


def balance_rows(cells):
    """cells: (balance row, shares, share change, cash flow row) per period."""
    rows = [["Cash"], ["Short-term investments"], ["Total debt"], ["Net cash (−: net debt)"], ["Deferred revenue"],
            ["Shares outstanding"], ["Share change"], ["Stock issued"], ["Buybacks"]]
    for bal, shares, change, cf in cells:
        both = val(bal, "cashAndShortTermInvestments")
        rows[0].append(amount(val(bal, "cashAndCashEquivalents")))
        rows[1].append(amount(val(bal, "shortTermInvestments")))
        rows[2].append(amount(val(bal, "totalDebt")))
        rows[3].append(amount(minus(both, val(bal, "totalDebt"))))
        rows[4].append(amount(deferred(bal)))
        rows[5].append(amount(shares))
        rows[6].append(pct(change))
        rows[7].append(amount(val(cf, "commonStockIssuance")))
        rows[8].append(amount(flip(val(cf, "commonStockRepurchased"))))
    return rows


def balance_section(c):
    bal_a, cf_a = by_date(c.bal_a), by_date(c.cf_a)
    annual = []
    for r in c.years:
        i = c.inc_a.index(r)
        now = shares_of(r)
        before = shares_of(c.inc_a[i + 1]) if c.shift(c.inc_a, i, 1) else None
        annual.append((bal_a.get(r["date"][:10]), now, growth(now, before), cf_a.get(r["date"][:10])))
    now = shares_of(c.inc_q[0])
    before = shares_of(c.inc_q[c.n]) if c.shift(c.inc_q, 0, c.n) else None
    annual.append((c.bal_q[0] if c.bal_ok else None, now, growth(now, before), c.ttm_rows()[1]))
    bal_q, cf_q = by_date(c.bal_q), by_date(c.cf_q)
    quarterly = []
    for d in c.q_rows:
        i = c.q_index(d)
        now = shares_of(c.inc_q[i])
        before = shares_of(c.inc_q[i + c.n]) if c.shift(c.inc_q, i, c.n) else None
        quarterly.append((bal_q.get(d), now, growth(now, before), cf_q.get(d)))
    out = ["## Balance sheet and funding", "", "Annual figures (balance sheet items at each period end)", ""]
    out += table([""] + c.cols, balance_rows(annual))
    out += ["", f"{unit_label(c.n)} figures (balance sheet items at each period end)", ""]
    out += table([""] + c.q_cols, balance_rows(quarterly))
    return out


def debt_ocf(bal, cf):
    debt, ocf = val(bal, "totalDebt"), val(cf, "operatingCashFlow")
    if debt is None or ocf is None:
        return "n/a"
    return "n/a (OCF negative)" if ocf <= 0 else f"{debt / ocf:.1f} yrs"


def runway(bal, cf):
    cash, fcf = val(bal, "cashAndShortTermInvestments"), val(cf, "freeCashFlow")
    if cash is None or fcf is None:
        return "n/a"
    return "n/a (FCF positive)" if fcf >= 0 else f"{cash / -fcf:.1f} yrs"


def debt_section(c):
    annual = c.annual(lambda inc, cf, bal: (debt_ocf(bal, cf), runway(bal, cf)))
    _, cf, bal = c.ttm_rows()
    annual.append((debt_ocf(bal, cf), runway(bal, cf)))
    out = ["## Debt and runway", "", "Annual figures", ""]
    out += table([""] + c.cols, [["Debt / OCF"] + [a for a, _ in annual], ["Cash runway"] + [b for _, b in annual]])
    return out


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def build(symbol, name):
    inc_q = rows_of(get("income-statement", symbol, period="quarter", limit=PERIODS))
    inc_a = rows_of(get("income-statement", symbol, period="annual", limit=YEARS))
    if not inc_q or not inc_a:
        return None, "no income statements"
    cf_a = rows_of(get("cash-flow-statement", symbol, period="annual", limit=YEARS_SHOWN))
    cf_q = rows_of(get("cash-flow-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
    bal_a = rows_of(get("balance-sheet-statement", symbol, period="annual", limit=YEARS_SHOWN))
    bal_q = rows_of(get("balance-sheet-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
    cf_q = drop_copies(cf_q, cf_a)
    gap = days(inc_q[0], inc_q[1]) if len(inc_q) > 1 else 0
    n, unit = (2, "half-year") if gap > 120 else (4, "quarter")
    stale_note = ""
    if days(inc_q[0], inc_a[0]) > STALE:
        stale_note = f"Annual figures left out: FMP's latest fiscal year ends {month(inc_a[0]['date'])}, more than 15 months before the latest {unit}."
        inc_a, cf_a, bal_a = [], [], []
    c = Company(inc_q, inc_a, cf_q, cf_a, bal_q, bal_a, n)
    cur = inc_q[0].get("reportedCurrency") or ""
    head = [f"# {symbol}" + (f": {name}" if name else ""), ""]
    head.append(f"Currency: {cur or 'n/a'} · Latest {unit}: {month(inc_q[0]['date'])}")
    if n == 2:
        head += ["", "Reports half-yearly: periods are half-years, and TTM is the last two half-years."]
    if stale_note:
        head += ["", stale_note]
    sections = [sales_section(c), cash_section(c), investment_section(c), balance_section(c), debt_section(c)]
    body = []
    for s in sections:
        body += [""] + s
    return "\n".join(head + ["", LEGEND] + body) + "\n", None


def write_batches(rows, step_dir):
    rows = sorted(rows, key=lambda r: (r["industry"], r["company_name"]))
    groups = [rows[k:k + BATCH_SIZE] for k in range(0, len(rows), BATCH_SIZE)]
    lines = [f"Batch {i + 1}: " + ", ".join(r["symbol"] for r in g) for i, g in enumerate(groups)]
    with open(os.path.join(step_dir, "funding_read_batches.md"), "w", encoding="utf-8") as fh:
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
    path = os.path.join(out_dir, "high_growth_ai_companies.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8", newline=""))) if os.path.exists(path) else []
    names = {r["symbol"]: r["company_name"] for r in rows}
    step_dir = os.path.join(out_dir, STEP)
    os.makedirs(step_dir, exist_ok=True)
    if args:
        symbols = [a.strip().upper() for a in args]
    else:
        if not rows:
            print("No high_growth_ai_companies.csv in the output folder.")
            sys.exit(1)
        symbols = [r["symbol"] for r in rows]
        write_batches(rows, step_dir)
    print(f"{len(symbols)} companies")
    for symbol in symbols:
        try:
            text, problem = build(symbol, names.get(symbol, ""))
        except Exception as e:
            text, problem = None, f"{type(e).__name__}: {e}"
        if problem:
            print(f"{symbol}: FAILED, {problem}")
            continue
        with open(os.path.join(step_dir, f"{symbol}_funding_sources.md"), "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
