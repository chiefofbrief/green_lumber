#!/usr/bin/env python3
"""
Current growth sources: the figures the current growth read works from, one file per company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/current_growth_sources.py" [--out DIR]
        Every company in confirmed_ai_companies.csv at the top of the output folder. Also writes
        current_growth_read_batches.md: every company, in industry order, in batches of BATCH_SIZE.
    python3 "AI Watchlist 2.0/current_growth_sources.py" SYMBOL [SYMBOL ...] [--out DIR]
        Only these companies; the batches file is left as it is.

Writes to part3_growth/10_current_growth_sources/ in the output folder: {SYMBOL}_current_growth_sources.md,
with the company's description (from confirmed_ai_companies.csv), a legend, then 1. Sales and gross margin, 2. What's driving it (acquisitions and the revenue breakdown
from part2_confirmed_ai_companies/5_ai_role_sources/parts/{SYMBOL}_revenue.md), 3. How growth is financed.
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
STEP = os.path.join("part3_growth", "10_current_growth_sources")
REVENUE_PARTS = os.path.join("part2_confirmed_ai_companies", "5_ai_role_sources", "parts")
BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
DELAY = 0.25          # seconds between FMP requests
RETRIES = 3
PERIODS = 20          # quarters fetched: 3 trailing-year windows, each with its acceleration
YEARS = 6             # fiscal years fetched: 5 shown, plus the year before the first for its growth
QUARTERS_SHOWN = 8    # quarters in each quarterly table
BATCH_SIZE = 30       # companies per current growth read session
STALE = 456           # days (15 months); a latest fiscal year ending longer before the latest quarter is out of date

LEGEND = """## Legend
- **Amounts:** in the company's reporting currency, shown in the header. T = trillions, B = billions, M = millions.
- **Periods:** each is labeled by the month it ends. FY = the company's fiscal year.
- **Half-yearly reporters:** a company that reports every six months has half-years in place of quarters, and its TTM is the last two half-years. The header says so.
- **TTM:** the last four reported quarters.
  - Sales, gross margin, acquisitions and free cash flow: those four quarters together.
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
- **Free cash flow:** operating cash flow − capital spending
- **Net cash:** cash + short-term investments − total debt
  - Total debt includes lease liabilities.
  - Negative means net debt.
- **Shares outstanding:** diluted weighted-average shares.
  - Share change: (shares ÷ shares a year earlier − 1) × 100. For a fiscal year, against the fiscal year before; for a quarter, and in the TTM column, against the same quarter a year earlier.
- **Annual and quarterly figures:** they come from separate FMP statements and do not always add up. A company can restate a year after reporting its quarters, and FMP's data has errors. Small gaps are normal; a sharp gap means one of the figures is wrong.
- **n/a:** the figure is not available, or a period is missing from FMP's data."""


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
    out = ["## 1. Sales and gross margin", ""]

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



def drivers_section(inc_a, cf_a, cf_q, inc_q, n, cols, revenue_md):
    years = inc_a[:5][::-1]
    acq = ["Acquisitions"] + annual_cells(years, cf_a, "acquisitionsNet", lambda v: amount(flip(v)))
    acq.append(amount(flip(total(cf_q, "acquisitionsNet", n))) if ttm_matches(cf_q, inc_q, n) else "n/a")
    out = ["## 2. What's driving it", "", "Annual acquisitions", ""]
    out += table([""] + cols, [acq])
    q_cols, q_rows = quarter_columns(inc_q)
    cf = by_date(cf_q)
    out += ["", f"{unit_label(n)} acquisitions", ""]
    out += table([""] + q_cols, [["Acquisitions"] + [amount(flip(num(cf[d].get("acquisitionsNet")))) if d in cf else "n/a"
                                                     for d in q_rows]])
    out += ["", "### Revenue breakdown", ""]
    lines = revenue_md.strip().split("\n") if revenue_md else []
    if lines and lines[0].startswith("## Revenue breakdown"):
        lines = lines[1:]
    out += ["#" + l if l.startswith("#") else l for l in lines] if lines else ["Not available."]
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
    out = ["## 3. How growth is financed", "", "Annual figures", ""]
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


def build(symbol, name, description, out_dir):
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
    drivers = drivers_section(inc_a, cf_a, cf_q, inc_q, n, cols, revenue_md)
    financing = financing_section(inc_a, cf_a, bal_a, inc_q, cf_q, bal_q, n, cols, shift)

    head = [f"# {symbol}" + (f": {name}" if name else ""), ""]
    head.append(f"Currency: {cur or 'n/a'} · Latest {unit}: {month(inc_q[0]['date'])}")
    if n == 2:
        head += ["", "Reports half-yearly: periods are half-years, and TTM is the last two half-years."]
    if stale_note:
        head += ["", stale_note]
    head += ["", "## Description", "", description or "Not in confirmed_ai_companies.csv."]
    text = "\n".join(head + ["", LEGEND, ""] + sales + [""] + drivers + [""] + financing) + "\n"
    return text, None


def write_batches(rows, step_dir):
    rows = sorted(rows, key=lambda r: (r["industry"], r["company_name"]))
    symbols = [r["symbol"] for r in rows]
    lines = [f"Batch {k // BATCH_SIZE + 1}: {', '.join(symbols[k:k + BATCH_SIZE])}"
             for k in range(0, len(symbols), BATCH_SIZE)]
    with open(os.path.join(step_dir, "current_growth_read_batches.md"), "w", encoding="utf-8") as fh:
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
    descriptions = {r["symbol"]: r["description"] for r in rows}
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
        text, problem = build(symbol, names.get(symbol, ""), descriptions.get(symbol, ""), out_dir)
        if problem:
            print(f"{symbol}: FAILED, {problem}")
            continue
        with open(os.path.join(step_dir, f"{symbol}_current_growth_sources.md"), "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
