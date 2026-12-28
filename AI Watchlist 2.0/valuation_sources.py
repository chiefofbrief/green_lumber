#!/usr/bin/env python3
"""
Valuation sources: the price and multiples the valuation read works from, one file per company.

Usage (from the repository root):
    python3 "AI Watchlist 2.0/valuation_sources.py" [--out DIR]
        Every company in high_growth_ai_companies.csv at the top of the output folder. Also writes
        valuation_read_batches.md: every company, in industry order, in batches of BATCH_SIZE.
    python3 "AI Watchlist 2.0/valuation_sources.py" SYMBOL [SYMBOL ...] [--out DIR]
        Only these companies; the batches file is left as it is.

Writes to part4_funding_valuation/valuation_sources/ in the output folder: {SYMBOL}_valuation_sources.md,
with a header (currency, latest period, price date, notes), a legend, then Quick reference, Price and the business,
and Gross margin, last ten fiscal years.
Figures come from FMP's income statements and balance sheets, its daily closing prices and its current quote.
Prices and market caps are in US dollars. Sales, net income, debt and cash in another currency are converted at
today's exchange rate for the multiples.
A company whose latest two periods are more than 120 days apart reports half-yearly: its periods are half-years.
If FMP's latest fiscal year ends more than 15 months before the latest quarter, the annual figures are left out, with a note.
Needs the FMP_API_KEY environment variable. Default output folder: AI Watchlist 2.0/output.
"""

import csv
import os
import sys
import time
from datetime import date, timedelta

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
STEP = os.path.join("part4_funding_valuation", "valuation_sources")

BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
DELAY = 0.25          # seconds between FMP requests
RETRIES = 3
PERIODS = 12          # quarters fetched: 8 shown, plus 4 before them for their growth and TTM figures
YEARS = 10            # fiscal years fetched, for the gross margin history
YEARS_LOW = 5         # fiscal years the gross margin low is taken over
QUARTERS_SHOWN = 8    # quarters in the price and business table
PRICE_DAYS = 365 * 4  # daily prices fetched: the table's two years, plus the year before for its price change
MATCH_DAYS = 7        # a price must be from a trading day at most this many days before the date it stands for
BATCH_SIZE = 10       # companies per valuation read session
STALE = 456           # days (15 months); a latest fiscal year ending longer before the latest quarter is out of date

LEGEND = """## Legend
- **Amounts:** sales and net income are in the company's reporting currency, shown in the header. T = trillions, B = billions, M = millions.
- **Prices, market cap and multiples:** in US dollars. Where the company reports in another currency, its sales, net income, debt and cash are converted at today's exchange rate to work out the multiples, so the multiples for past quarters also use today's rate.
- **Periods:** each is labeled by the month it ends. FY = the company's fiscal year.
- **Half-yearly reporters:** a company that reports every six months has half-years in place of quarters, and its TTM is the last two half-years. The header says so.
- **TTM:** the last four reported quarters, together. In the table, each quarter's TTM figures are for the four quarters ending with it.
- **Today:** the latest closing price, with the latest quarter's figures.
- **Share price:** the closing price on the last trading day of the period, or today.
- **Price change, 1 yr:** (share price ÷ the share price a year earlier − 1) × 100. Shown as n/a where the shares did not trade a year earlier.
- **1-month change:** (today's price ÷ the price a month earlier − 1) × 100.
- **vs 52-week high:** (today's price ÷ the highest closing price of the last year − 1) × 100. Shown as 0.0% when today's price is the high.
- **Sales growth, 1 yr:** (the quarter's sales ÷ the same quarter's sales a year earlier − 1) × 100.
- **Gross margin:** gross profit ÷ sales × 100
- **Net income:** reported (GAAP) net income for the quarter. It includes one-off gains and charges.
- **Market cap:** share price × shares. A period uses the smaller of its basic and diluted weighted-average shares; Today uses the larger of FMP's current share count and the latest period's shares. A period's count can be too low after a large share issue, or where some shares sit outside the listed class, which makes that period's multiples too low.
- **Enterprise value (EV):** market cap + total debt − cash and short-term investments. Total debt includes lease liabilities. The debt and cash are from the period's balance sheet.
- **EV/sales (TTM):** EV ÷ TTM sales.
- **P/E (TTM):** market cap ÷ TTM net income. Shown as n/a (loss) where TTM net income is zero or negative.
- **Gross margin vs 5-yr low:** TTM gross margin − the lowest gross margin of the last five fiscal years, in percentage points (pp). Where fewer than five years are available, the figure says how many it covers. Negative means today's margin is below every one of those years.
- **Share change (1 yr):** (diluted weighted-average shares in the latest quarter ÷ the same quarter a year earlier − 1) × 100.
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


def fx_rate(currency):
    """US dollars per unit of the reporting currency; None if FMP has no rate."""
    if not currency or currency == "USD":
        return 1.0
    for pair, invert in ((f"{currency}USD", False), (f"USD{currency}", True)):
        d = get("quote-short", pair)
        if isinstance(d, list) and d and num(d[0].get("price")):
            p = num(d[0]["price"])
            return 1 / p if invert else p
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


def growth(cur, prev):
    if cur is None or prev is None or prev <= 0:
        return None
    return (cur / prev - 1) * 100


def share(part, whole):
    return None if part is None or whole is None or whole <= 0 else part / whole * 100


def days(newer, older):
    return (date.fromisoformat(newer["date"][:10]) - date.fromisoformat(older["date"][:10])).days


def month(d):
    return date.fromisoformat(d[:10]).strftime("%b %Y")


def unit_label(n):
    return "Half-yearly" if n == 2 else "Quarterly"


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


def times(v):
    return "n/a" if v is None else f"{v:.1f}x".replace("-", "−")


def price_fmt(v):
    return "n/a" if v is None else f"{v:,.2f}"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------

class Daily:
    """A daily series (closing prices), looked up by date."""

    def __init__(self, rows, key):
        self.points = sorted((r["date"][:10], num(r.get(key))) for r in rows if num(r.get(key)))

    def latest(self):
        return self.points[-1] if self.points else (None, None)

    def on(self, d):
        """The value on the last trading day on or before d, if that day is at most MATCH_DAYS before d."""
        target = d if isinstance(d, date) else date.fromisoformat(d[:10])
        best = None
        for day, v in self.points:
            if date.fromisoformat(day) > target:
                break
            best = (day, v)
        if best is None or (target - date.fromisoformat(best[0])).days > MATCH_DAYS:
            return None
        return best[1]

    def high(self, start, end):
        vals = [v for day, v in self.points if start <= date.fromisoformat(day) <= end]
        return max(vals) if vals else None


class Company:
    """A company's statements and prices, with its periods worked out."""

    def __init__(self, inc_q, inc_a, bal_q, prices, shares_now, fx, n):
        self.inc_q, self.inc_a, self.prices, self.shares_now, self.fx, self.n = inc_q, inc_a, prices, shares_now, fx, n
        self.bal = {r["date"][:10]: r for r in bal_q}
        self.shown = list(range(min(QUARTERS_SHOWN, len(inc_q))))[::-1]   # indexes of the quarters shown, oldest first

    def shift(self, i, k):
        """True if inc_q[i + k] ends about k periods before inc_q[i] (no missing period in between)."""
        if i + k >= len(self.inc_q):
            return False
        return abs(days(self.inc_q[i], self.inc_q[i + k]) - k * 365 / self.n) <= 45

    def ttm(self, i, key):
        """Sum of key over the n periods ending with inc_q[i]; None if any is missing or a period is skipped."""
        if not self.shift(i, self.n - 1):
            return None
        vals = [num(r.get(key)) for r in self.inc_q[i:i + self.n]]
        return None if any(v is None for v in vals) else sum(vals)

    def net_debt(self, i):
        """Total debt − cash and short-term investments at the end of inc_q[i], in the reporting currency."""
        bal = self.bal.get(self.inc_q[i]["date"][:10])
        if not bal:
            return None
        debt, cash = num(bal.get("totalDebt")), num(bal.get("cashAndShortTermInvestments"))
        return None if debt is None or cash is None else debt - cash

    def multiples(self, cap, i):
        """(EV/sales, P/E) for a market cap in US dollars against the TTM ending with inc_q[i]."""
        sales, income, nd = self.ttm(i, "revenue"), self.ttm(i, "netIncome"), self.net_debt(i)
        if cap is None or self.fx is None:
            return None, None
        ev_sales = (cap + nd * self.fx) / (sales * self.fx) if sales and sales > 0 and nd is not None else None
        pe = cap / (income * self.fx) if income is not None and income > 0 else "loss" if income is not None else None
        return ev_sales, pe

    def shares(self, i):
        """The smaller of inc_q[i]'s basic and diluted weighted-average shares.
        Diluted can never be below basic, so a lower diluted figure means FMP's basic figure is wrong."""
        counts = [reported(num(self.inc_q[i].get(k))) for k in ("weightedAverageShsOut", "weightedAverageShsOutDil")]
        return min([s for s in counts if s], default=None)

    def cap(self, i, price):
        """Market cap in US dollars: price × the period's shares."""
        shares = self.shares(i)
        return None if price is None or shares is None else price * shares

    def today_cap(self):
        """Today's closing price × the larger of FMP's current share count and the latest quarter's shares.
        The current count can miss a share class, and the quarter's average lags shares issued since; both undercount."""
        counts = [s for s in (self.shares_now, self.shares(0)) if s]
        return self.prices.latest()[1] * max(counts) if counts else None

    def margin(self, row):
        return share(num(row.get("grossProfit")), num(row.get("revenue")))

    def ttm_margin(self):
        return share(self.ttm(0, "grossProfit"), self.ttm(0, "revenue"))


def pe_fmt(v):
    return "n/a (loss)" if v == "loss" else times(v)


def five_year_low(c):
    """TTM gross margin − the lowest of the last five fiscal years, and how many years that covers."""
    margins = [m for m in (c.margin(r) for r in c.inc_a[:YEARS_LOW]) if m is not None]
    now = c.ttm_margin()
    if now is None or not margins:
        return "n/a"
    covers = "" if len(margins) == YEARS_LOW else f" (covers {len(margins)} year{'s' if len(margins) != 1 else ''})"
    return pp(now - min(margins)) + covers


def quick_section(c):
    today_day, today_price = c.prices.latest()
    today = date.fromisoformat(today_day)
    month_ago = c.prices.on(today - timedelta(days=30))
    year_ago = c.prices.on(today - timedelta(days=365))
    high = c.prices.high(today - timedelta(days=365), today)
    ev_sales, pe = c.multiples(c.today_cap(), 0)
    shares_now = reported(num(c.inc_q[0].get("weightedAverageShsOutDil")))
    shares_then = reported(num(c.inc_q[c.n].get("weightedAverageShsOutDil"))) if c.shift(0, c.n) else None
    vs_high = growth(today_price, high)
    header = ["Price", "1-month change", "1-year change", "vs 52-week high", "EV/sales (TTM)", "P/E (TTM)",
              "Gross margin vs 5-yr low", "Share change (1 yr)"]
    row = [price_fmt(today_price), pct(growth(today_price, month_ago)), pct(growth(today_price, year_ago)),
           pct(vs_high), times(ev_sales), pe_fmt(pe), five_year_low(c) if c.inc_a else "n/a",
           pct(growth(shares_now, shares_then))]
    return ["## Quick reference", ""] + table(header, [row])


def business_section(c):
    rows = [["Share price"], ["Price change, 1 yr"], ["Sales"], ["Sales growth, 1 yr"], ["Gross margin"],
            ["Net income"], ["EV/sales (TTM)"], ["P/E (TTM)"]]
    for i in c.shown:
        r = c.inc_q[i]
        end = date.fromisoformat(r["date"][:10])
        price, before = c.prices.on(end), c.prices.on(end - timedelta(days=365))
        ev_sales, pe = c.multiples(c.cap(i, price), i)
        rev = num(r.get("revenue"))
        prior = num(c.inc_q[i + c.n].get("revenue")) if c.shift(i, c.n) else None
        cells = [price_fmt(price), pct(growth(price, before)), amount(rev), pct(growth(rev, prior)),
                 plain_pct(c.margin(r)), amount(num(r.get("netIncome"))), times(ev_sales), pe_fmt(pe)]
        for row, cell in zip(rows, cells):
            row.append(cell)
    today_day, today_price = c.prices.latest()
    today = date.fromisoformat(today_day)
    ev_sales, pe = c.multiples(c.today_cap(), 0)
    today_cells = [price_fmt(today_price), pct(growth(today_price, c.prices.on(today - timedelta(days=365)))),
                   "", "", "", "", times(ev_sales), pe_fmt(pe)]
    for row, cell in zip(rows, today_cells):
        row.append(cell)
    header = [""] + [month(c.inc_q[i]["date"]) for i in c.shown] + ["Today"]
    note = (f"{unit_label(c.n)} figures. Sales, gross margin and net income are for each period; "
            "EV/sales and P/E use the TTM ending with it. Today uses today's price with the latest period's figures.")
    return ["## Price and the business", "", note, ""] + table(header, rows)


def margin_section(c):
    ten = c.inc_a[:YEARS][::-1]
    header = [""] + [f"FY {month(r['date'])}" for r in ten] + ["TTM"]
    row = ["Gross margin"] + [plain_pct(c.margin(r)) for r in ten] + [plain_pct(c.ttm_margin())]
    return ["## Gross margin, last ten fiscal years", ""] + table(header, [row])


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def build(symbol, name):
    inc_q = rows_of(get("income-statement", symbol, period="quarter", limit=PERIODS))
    inc_a = rows_of(get("income-statement", symbol, period="annual", limit=YEARS))
    if len(inc_q) < 2:
        return None, "no income statements"
    bal_q = rows_of(get("balance-sheet-statement", symbol, period="quarter", limit=QUARTERS_SHOWN))
    start = (date.today() - timedelta(days=PRICE_DAYS)).isoformat()
    prices = Daily(get("historical-price-eod/light", symbol, **{"from": start}) or [], "price")
    if not prices.points:
        return None, "no price history"
    quote = get("quote", symbol)
    q = quote[0] if isinstance(quote, list) and quote else {}
    cap, quote_price = num(q.get("marketCap")), num(q.get("price"))
    shares_now = cap / quote_price if cap and quote_price else None
    currency = inc_q[0].get("reportedCurrency") or ""
    fx = fx_rate(currency)
    gap = days(inc_q[0], inc_q[1])
    n, unit = (2, "half-year") if gap > 120 else (4, "quarter")
    notes = []
    if n == 2:
        notes.append("Reports half-yearly: periods are half-years, and TTM is the last two half-years.")
    if inc_a and days(inc_q[0], inc_a[0]) > STALE:
        notes.append(f"Gross margin history left out: FMP's latest fiscal year ends {month(inc_a[0]['date'])}, "
                     f"more than 15 months before the latest {unit}.")
        inc_a = []
    if currency and currency != "USD":
        notes.append(f"Sales and net income are in {currency}; prices, market cap and the multiples are in US dollars."
                     if fx else f"No exchange rate for {currency}: the multiples show n/a.")
    c = Company(inc_q, inc_a, bal_q, prices, shares_now, fx, n)
    head = [f"# {symbol}" + (f": {name}" if name else ""), "",
            f"Currency: {currency or 'n/a'} · Latest {unit}: {month(inc_q[0]['date'])} · "
            f"Price as of {date.fromisoformat(prices.latest()[0]).strftime('%b %d, %Y')}"]
    for note in notes:
        head += ["", note]
    sections = [quick_section(c), business_section(c)]
    if inc_a:
        sections.append(margin_section(c))
    body = []
    for s in sections:
        body += [""] + s
    return "\n".join(head + ["", LEGEND] + body) + "\n", None


def write_batches(rows, step_dir):
    rows = sorted(rows, key=lambda r: (r["industry"], r["company_name"]))
    groups = [rows[k:k + BATCH_SIZE] for k in range(0, len(rows), BATCH_SIZE)]
    lines = [f"Batch {i + 1}: " + ", ".join(r["symbol"] for r in g) for i, g in enumerate(groups)]
    with open(os.path.join(step_dir, "valuation_read_batches.md"), "w", encoding="utf-8") as fh:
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
        with open(os.path.join(step_dir, f"{symbol}_valuation_sources.md"), "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"{symbol}: written")


if __name__ == "__main__":
    main()
