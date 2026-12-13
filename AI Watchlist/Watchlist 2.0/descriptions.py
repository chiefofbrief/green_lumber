#!/usr/bin/env python3
"""
Watchlist 2.0, Step 1: descriptions.

Usage (from the repository root):
    python3 descriptions.py [--out DIR]

The starting universe for discovery. The same filters as scripts/screener scripts/large_actives_with_metrics.py,
plus a 10% growth floor, and only the columns the next steps need.

  filters (identical to large_actives_with_metrics.py):
      active common stock on NASDAQ, NYSE, AMEX, OTC, PNK (no ETFs or funds)
      industry exclusion (EXCLUDED_INDUSTRIES)
      market cap        >= $1B
      dollar volume     >= $1M / day   (price x volume, from the screener)
      prior-year sales  >= $10M USD    (after currency conversion; dropped if the rate does not resolve)
  added:
      growth floor: TTM sales growth >= 10% OR latest-quarter YoY sales growth >= 10%

  calls: company-screener (one per exchange); per company, profile and quarterly income statement;
         quote-short for exchange rates.

Output: descriptions.csv with symbol, company_name, industry, description.
API key: FMP_API_KEY.
"""
import csv
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

BASE = "https://financialmodelingprep.com/stable"
API_KEY = os.environ.get("FMP_API_KEY")
EXCHANGES = ["NASDAQ", "NYSE", "AMEX", "OTC", "PNK"]
MIN_MARKET_CAP = 1_000_000_000
MIN_DOLLAR_VOLUME = 1_000_000
MIN_PRIOR_SALES_USD = 10_000_000
MIN_GROWTH_PCT = 10
RATE_PER_SEC = 4.8
WORKERS = 5
MAX_RETRIES = 5
TIMEOUT = 60
LIM = 200000
CAP = 10000
CALLS_PER_SYMBOL = 2

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
OUT_COLS = ["symbol", "company_name", "industry", "description"]

# Identical to large_actives_with_metrics.py.
EXCLUDED_INDUSTRIES = {
    # balance-sheet / special-accounting financials
    "Banks - Regional", "Banks - Diversified", "Banks",
    "Asset Management", "Asset Management - Cryptocurrency",
    "Financial - Capital Markets", "Financial - Mortgages",
    "Financial - Diversified", "Financial - Conglomerates",
    "Investment - Banking & Investment Services",
    "Insurance - Property & Casualty", "Insurance - Diversified", "Insurance - Life",
    "Insurance - Specialty", "Insurance - Brokers", "Insurance - Reinsurance",
    # real estate: REITs (FFO not FCF) + operators
    "REIT - Retail", "REIT - Specialty", "REIT - Industrial", "REIT - Residential",
    "REIT - Mortgage", "REIT - Healthcare Facilities", "REIT - Office",
    "REIT - Hotel & Motel", "REIT - Diversified",
    "Real Estate - Services", "Real Estate - Development", "Real Estate - Diversified",
    # monetary / precious metals (price-driven, no productive utility)
    "Gold", "Silver", "Other Precious Metals",
    # binary trial-outcome lottery (big pharma is a different industry, kept)
    "Biotechnology",
}


class RateLimiter:
    def __init__(self, per_sec):
        self.interval = 1.0 / per_sec
        self.lock = threading.Lock()
        self.next_t = time.monotonic()

    def wait(self):
        with self.lock:
            now = time.monotonic()
            if self.next_t > now:
                time.sleep(self.next_t - now)
            self.next_t = max(now, self.next_t) + self.interval


limiter = RateLimiter(RATE_PER_SEC)
session = requests.Session()


def gated_get(url):
    for attempt in range(MAX_RETRIES):
        limiter.wait()
        try:
            r = session.get(url, timeout=TIMEOUT)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(3 * (attempt + 1))
                continue
            if r.status_code != 200:
                return None
            return r.json()
        except requests.RequestException:
            time.sleep(2 * (attempt + 1))
    return None


def _f(x):
    try:
        return float(x) if x not in (None, "") else 0.0
    except (TypeError, ValueError):
        return 0.0


def _num(x):
    try:
        return float(x) if x is not None else None
    except (TypeError, ValueError):
        return None


def _ssum(lst, a, b):
    if b > len(lst):
        return None
    seg = lst[a:b]
    return None if any(v is None for v in seg) else sum(seg)


# ---------------- baseline + industry exclusion + cap/$-vol filters (identical) ----------------
def screener(exchange):
    q = {"exchange": exchange, "isEtf": "false", "isFund": "false",
         "isActivelyTrading": "true", "marketCapMoreThan": MIN_MARKET_CAP - 1,
         "limit": LIM, "apikey": API_KEY}
    url = f"{BASE}/company-screener?" + "&".join(f"{k}={v}" for k, v in q.items())
    r = requests.get(url, timeout=TIMEOUT)
    r.raise_for_status()
    d = r.json()
    if not isinstance(d, list):
        raise RuntimeError(f"unexpected response for {exchange}: {str(d)[:160]}")
    if len(d) >= CAP:
        sys.exit(f"\n*** CAP HIT: '{exchange}' returned {len(d)} rows (>= {CAP}). "
                 f"Likely truncated. STOPPING so you can decide how to page it. ***")
    return d


def get_baseline():
    by_symbol = {}
    for ex in EXCHANGES:
        for r in screener(ex):
            sym = (r.get("symbol") or "").strip()
            if not sym or sym in by_symbol:
                continue
            by_symbol[sym] = {"symbol": sym, "company_name": r.get("companyName", ""),
                              "market_cap_usd": r.get("marketCap", ""),
                              "industry": r.get("industry", ""), "volume": r.get("volume", ""),
                              "exchange": ex, "_price": r.get("price", "")}
    active = list(by_symbol.values())
    n_excl = sum(1 for r in active if (r.get("industry") or "").strip() in EXCLUDED_INDUSTRIES)
    large = [r for r in active
             if (r.get("industry") or "").strip() not in EXCLUDED_INDUSTRIES
             and _f(r["market_cap_usd"]) >= MIN_MARKET_CAP
             and _f(r["_price"]) * _f(r["volume"]) >= MIN_DOLLAR_VOLUME]
    print(f"Active universe: {len(active):,}  ->  excluded industries: -{n_excl:,}  ->  "
          f"marketCap>=$1B & $-vol>=$1M/day: {len(large):,}")
    return large


# ---------------- per company: profile + quarterly income statement ----------------
def enrich(symbol):
    q = requests.utils.quote(symbol)
    out = {"description": "", "reportedCurrency": "", "_sales_ttm_prior_local": None,
           "growth_ttm": None, "growth_latest_q": None}
    p = gated_get(f"{BASE}/profile?symbol={q}&apikey={API_KEY}")
    if isinstance(p, list) and p:
        out["description"] = p[0].get("description") or ""
    d = gated_get(f"{BASE}/income-statement?symbol={q}&period=quarter&limit=12&apikey={API_KEY}")
    if isinstance(d, list) and d:
        d = sorted(d, key=lambda r: r.get("date") or "", reverse=True)
        out["reportedCurrency"] = d[0].get("reportedCurrency") or ""
        rev = [_num(r.get("revenue")) for r in d]
        rn, rp = _ssum(rev, 0, 4), _ssum(rev, 4, 8)
        out["_sales_ttm_prior_local"] = rp
        if rn is not None and rp not in (None, 0):
            out["growth_ttm"] = (rn / rp - 1) * 100
        if len(rev) >= 5 and rev[0] is not None and rev[4] not in (None, 0):
            out["growth_latest_q"] = (rev[0] / rev[4] - 1) * 100
    return out


# ---------------- FX (identical) ----------------
def fx_rate(cur):
    if cur == "USD":
        return 1.0
    d = gated_get(f"{BASE}/quote-short?symbol={cur}USD&apikey={API_KEY}")
    if isinstance(d, list) and d and d[0].get("price"):
        return d[0]["price"]
    d = gated_get(f"{BASE}/quote-short?symbol=USD{cur}&apikey={API_KEY}")
    if isinstance(d, list) and d and d[0].get("price"):
        return 1.0 / d[0]["price"]
    return None


def main():
    args = sys.argv[1:]
    out_dir = OUT_DIR
    if "--out" in args:
        out_dir = args[args.index("--out") + 1]
    if not API_KEY:
        sys.exit("FMP_API_KEY is not set in the environment.")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "descriptions.csv")

    t0 = time.monotonic()
    base = get_baseline()
    total = len(base)
    print(f"Enriching {total:,} names ({CALLS_PER_SYMBOL} calls each, "
          f"~{CALLS_PER_SYMBOL * total / RATE_PER_SEC / 60:.1f} min)...")
    enriched, done = {}, 0
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(enrich, r["symbol"]): r["symbol"] for r in base}
        for fut in as_completed(futs):
            enriched[futs[fut]] = fut.result()
            done += 1
            if done % 250 == 0 or done == total:
                print(f"  {done:,}/{total:,}  ({(time.monotonic()-t0)/60:.1f} min)")
    merged = [{**r, **enriched.get(r["symbol"], {})} for r in base]

    currencies = sorted({r["reportedCurrency"] for r in merged if r.get("reportedCurrency")})
    fx = {c: fx_rate(c) for c in currencies}

    # Prior-year sales filter, in USD (identical FX policy: an unresolved non-USD rate drops the name).
    sales_ok = []
    for r in merged:
        cur, spl = r.get("reportedCurrency"), r.get("_sales_ttm_prior_local")
        rate = 1.0 if cur in (None, "", "USD") else fx.get(cur)
        if rate and spl is not None and spl * rate >= MIN_PRIOR_SALES_USD:
            sales_ok.append(r)

    # Growth floor: TTM growth or latest-quarter YoY growth at least 10%.
    kept = [r for r in sales_ok
            if any(g is not None and g >= MIN_GROWTH_PCT for g in (r.get("growth_ttm"), r.get("growth_latest_q")))]
    kept.sort(key=lambda r: r["symbol"])

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=OUT_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(kept)

    print(f"\nSaved: {out_path}")
    print(f"Baseline: {total:,}  |  prior-year sales >= $10M USD: {len(sales_ok):,}  |  "
          f"growth floor (>= {MIN_GROWTH_PCT}%): {len(kept):,}")
    print(f"Elapsed: {(time.monotonic()-t0)/60:.1f} min")


if __name__ == "__main__":
    main()
