#!/usr/bin/env python3
"""
Figures for refreshing companies on the AI watchlist, from FMP financial statements.

Usage (from the repository root, with FMP_API_KEY set):
    python3 "AI Watchlist/scripts/watchlist_numbers.py" SYMBOL [SYMBOL ...]

Writes AI Watchlist/scratch/{SYMBOL}_numbers.md: every figure the refresh prompts use,
each with its definition; and AI Watchlist/scratch/{SYMBOL}_statements.json: the full
income statements, balance sheets and cash flow statements (annual and quarterly) as
fetched, for checking a figure that needs explaining. Does not need the screener: the growth and valuation figures
use the same definitions as large_actives_with_metrics.py, and the financial status
figures the same definitions as the original Strength pass.

Fetches use the existing numbers script (scripts/stock scripts/numbers.py), unchanged,
plus FMP profile, stock-price-change and quote-short (for currency conversion).

TTM means the last four reported quarters, or the last two half-years for companies
that report half-yearly; the file says which.
"""

import importlib.util
import json
import os
import sys
import time
from datetime import date

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(REPO, "AI Watchlist", "scratch")
BASE = "https://financialmodelingprep.com/stable"
KEY = os.environ.get("FMP_API_KEY")

# numbers.py shadows the stdlib `numbers` module, so load it under another name.
_spec = importlib.util.spec_from_file_location(
    "fmp_numbers", os.path.join(REPO, "scripts", "stock scripts", "numbers.py"))
fmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fmp)
sf, div = fmp.sf, fmp.div


def get(endpoint, params):
    params = dict(params, apikey=KEY)
    for attempt in range(3):
        try:
            r = requests.get(f"{BASE}/{endpoint}", params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
        except requests.RequestException:
            pass
        time.sleep(1 + attempt)
    return None


def fx_rate(cur):
    """USD per unit of the reporting currency (same method as the screener)."""
    if not cur or cur == "USD":
        return 1.0
    d = get("quote-short", {"symbol": f"{cur}USD"})
    if isinstance(d, list) and d and d[0].get("price"):
        return d[0]["price"]
    d = get("quote-short", {"symbol": f"USD{cur}"})
    if isinstance(d, list) and d and d[0].get("price"):
        return 1.0 / d[0]["price"]
    return None


def desc(lst):
    return sorted([x for x in (lst or []) if x.get("date")], key=lambda x: x["date"], reverse=True)


def ssum(vals):
    vals = [sf(v) for v in vals]
    return None if not vals or any(v is None for v in vals) else sum(vals)


def figures(sym, raw, profile, change):
    inc = desc(raw.get("inc_q"))
    cf = desc(raw.get("cf_q"))
    bal = desc(raw.get("bal_q"))
    ds = [date.fromisoformat(x["date"]) for x in inc[:2]]
    semi = len(ds) == 2 and (ds[0] - ds[1]).days > 120
    n = 2 if semi else 4
    f = {"semi": semi, "currency": inc[0].get("reportedCurrency") if inc else None}

    # Growth (screener definitions; periods of n quarters or halves)
    rev = [sf(x.get("revenue")) for x in inc]
    gp = [sf(x.get("grossProfit")) for x in inc]
    ni = [sf(x.get("netIncome")) for x in inc]
    rn, rp, rpp = ssum(rev[0:n]), ssum(rev[n:2 * n]), ssum(rev[2 * n:3 * n])
    f["sales_ttm"] = rn
    f["ni_ttm"] = ssum(ni[0:n])
    f["g_ttm"] = div(rn, rp) - 1 if rn is not None and rp else None
    f["g_q"] = rev[0] / rev[n] - 1 if len(rev) > n and rev[0] is not None and rev[n] else None
    f["acc_ttm"] = ((rn / rp - 1) - (rp / rpp - 1)) if rn is not None and rp and rpp else None
    f["acc_q"] = ((rev[0] / rev[n] - 1) - (rev[n] / rev[2 * n] - 1)) \
        if len(rev) > 2 * n and rev[0] is not None and rev[n] and rev[2 * n] else None
    gn = ssum(gp[0:n])
    gm = div(gn, rn) if gn is not None and rn else None
    ia = desc(raw.get("inc_a"))[:5]
    ms = [sf(x.get("grossProfit")) / sf(x.get("revenue")) for x in ia
          if sf(x.get("grossProfit")) is not None and sf(x.get("revenue"))]
    f["gm"] = gm
    f["gm_vs_low"] = (gm - min(ms)) if gm is not None and ms else None
    f["gm_years"] = len(ms)

    # Financial status (Strength pass definitions)
    cf_by = {x["date"]: x for x in cf}
    rows = [(i, cf_by.get(i["date"])) for i in inc[:n]]
    if len(rows) == n and all(c for _, c in rows):
        s = lambda src, k: sum(sf(x.get(k)) or 0 for x in src)
        r = s([i for i, _ in rows], "revenue")
        ocf = s([c for _, c in rows], "operatingCashFlow")
        fcf = s([c for _, c in rows], "freeCashFlow")
        sbc = s([c for _, c in rows], "stockBasedCompensation")
        capex = s([c for _, c in rows], "capitalExpenditure")
        da = s([c for _, c in rows], "depreciationAndAmortization")
        f.update(ocf=ocf, fcf=fcf, ocf_m=div(ocf, r), fcf_m=div(fcf, r), capex_m=div(abs(capex), r),
                 sbc_m=div(sbc, r) if sbc else None, capex_da=div(abs(capex), da) if da else None)
    if bal:
        b = bal[0]
        debt = sf(b.get("totalDebt"))
        cash = sf(b.get("cashAndShortTermInvestments")) or sf(b.get("cashAndCashEquivalents"))
        f.update(cash_only=sf(b.get("cashAndCashEquivalents")), sti=sf(b.get("shortTermInvestments")))
        f.update(debt=debt, cash=cash,
                 net_debt=(debt - cash) if debt is not None and cash is not None else None,
                 debt_ocf=div(debt, f.get("ocf")) if f.get("ocf") and f["ocf"] > 0 else None)
        # Cash runway: years of cash and short-term investments at the current rate of free cash outflow.
        if f.get("fcf") is not None and f["fcf"] < 0 and cash is not None:
            f["runway"] = cash / -f["fcf"]
    if len(inc) > n:
        cur = sf(inc[0].get("weightedAverageShsOut")) or sf(inc[0].get("weightedAverageShsOutDil"))
        ago = sf(inc[n].get("weightedAverageShsOut")) or sf(inc[n].get("weightedAverageShsOutDil"))
        f["shares"] = div(cur - ago, ago) if cur is not None and ago else None
    ia_by = {x["date"]: x for x in (raw.get("inc_a") or [])}
    hist = []
    for c in desc(raw.get("cf_a"))[:5]:
        i = ia_by.get(c["date"])
        if i:
            hist.append((fmp.period_label(i), div(sf(c.get("freeCashFlow")), sf(i.get("revenue")))))
    f["fcf_hist"] = list(reversed(hist))

    # Valuation (screener definitions, in USD)
    q = (raw.get("quote") or [{}])[0] if isinstance(raw.get("quote"), list) else (raw.get("quote") or {})
    mc, price, hi = sf(q.get("marketCap")), sf(q.get("price")), sf(q.get("yearHigh"))
    fx = fx_rate(f["currency"])
    f.update(mcap=mc, price=price, fx=fx)
    if mc and fx and rn and f.get("debt") is not None and f.get("cash") is not None:
        f["sales_usd"] = rn * fx
        f["ev_sales"] = (mc + (f["debt"] - f["cash"]) * fx) / (rn * fx)
    if mc and fx and f["ni_ttm"] and f["ni_ttm"] > 0:
        f["pe"] = mc / (f["ni_ttm"] * fx)
    f["chg_1y"] = sf(change.get("1Y")) if change else None
    f["vs_high"] = (price / hi - 1) if price and hi else None
    f["seg"], f["seg_fy"], f["seg_prior_fy"] = fmp.segmentation(raw.get("seg"), raw.get("inc_a"))
    f["seg_cov"] = fmp.segment_coverage(raw.get("seg"), raw.get("inc_a"))
    segs = [x for x in (raw.get("seg") or []) if isinstance(x, dict) and x.get("date")]
    if segs:
        d = date.fromisoformat(max(segs, key=lambda x: x.get("fiscalYear", 0))["date"][:10])
        f["seg_end"] = d.strftime("%B %Y")
    f["description"] = (profile or {}).get("description") or ""
    f["name"] = (profile or {}).get("companyName") or sym
    return f


def pct(v):
    return "-" if v is None else f"{v * 100:.1f}%"


def pp(v):
    return "-" if v is None else f"{v * 100:+.1f}pp"


def yrs(n):
    """Shown after a five-year figure that covers fewer than five years, e.g. " (4 yrs)"."""
    return f" ({n} yr{'s' if n != 1 else ''})" if n and n < 5 else ""


def bn(v):
    return "-" if v is None else f"${v / 1e9:,.2f}B"


def seg_amt(v, cur):
    """Segment revenue is in the reporting currency, so it carries the currency code, not $."""
    return "-" if v is None else f"{v / 1e9:,.2f}B {cur or ''}".rstrip()


def write(sym, f):
    per = "last two half-years" if f["semi"] else "last four quarters"
    latest = "latest half-year" if f["semi"] else "latest quarter"
    nd = f.get("net_debt")
    netdebt = "-" if nd is None else (f"net cash {abs(nd) / 1e9:,.1f}B" if nd < 0 else f"net debt {nd / 1e9:,.1f}B")
    if nd is not None and f.get("cash_only") is not None:
        split = f"cash {f['cash_only'] / 1e9:,.1f}B, short-term investments {(f.get('sti') or 0) / 1e9:,.1f}B"
        netdebt += f" ({f['currency']}; {split})" if f.get("currency") else f" ({split})"
    elif f.get("currency"):
        netdebt += f" ({f['currency']})"
    if f.get("debt_ocf") is not None:
        dto = f"{f['debt_ocf']:.1f} yrs"
    elif f.get("ocf") is not None and f["ocf"] <= 0:
        dto = "n/a (OCF negative)"
    else:
        dto = "-"
    if f.get("runway") is not None:
        runway = f"{f['runway']:.1f} yrs"
    elif f.get("fcf") is not None and f["fcf"] >= 0:
        runway = "n/a (FCF positive)"
    else:
        runway = "-"
    hist = " / ".join(f"{lbl} {pct(v)}" for lbl, v in f["fcf_hist"]) or "-"
    sc = "-" if f.get("shares") is None else f"{f['shares'] * 100:+.1f}%"
    pe = "-" if f.get("pe") is None else f"{f['pe']:.1f}"
    evs = "-" if f.get("ev_sales") is None else f"{f['ev_sales']:.2f}x"
    chg = "-" if f.get("chg_1y") is None else f"{f['chg_1y']:+.1f}%"
    price = "-" if not f.get("price") else f"{f['price']:,.2f}"
    L = [f"# {sym} — {f['name']}: figures", "",
         f"Fetched {date.today().isoformat()} from FMP. TTM = {per}. A dash means not available, not zero.", "",
         "## Description", "", f["description"] or "-", "",
         "## Growth", "",
         "| Figure | Value | Definition |", "|---|---|---|",
         f"| Sales TTM | {bn(f.get('sales_usd'))} | Sales over the {per}, in USD |",
         f"| Market cap | {bn(f.get('mcap'))} | From quote, in USD |",
         f"| Sales growth TTM | {pct(f.get('g_ttm'))} | TTM sales vs the prior TTM |",
         f"| Sales growth latest Q (YoY) | {pct(f.get('g_q'))} | The {latest}'s sales vs the same period a year earlier |",
         f"| TTM growth accel | {pp(f.get('acc_ttm'))} | TTM growth now minus TTM growth a year ago |",
         f"| 4Q growth accel | {pp(f.get('acc_q'))} | Latest-period YoY growth minus the same figure a year earlier |",
         f"| Gross margin (TTM) | {pct(f.get('gm'))} | Gross profit / sales, TTM |",
         f"| Gross margin vs 5-yr low | {pp(f.get('gm_vs_low'))}{yrs(f.get('gm_years')) if f.get('gm_vs_low') is not None else ''} | TTM gross margin minus the lowest of the last five fiscal years (the number of years is shown when fewer than five) |",
         "", "## Financial status", "",
         "| Figure | Value | Definition |", "|---|---|---|",
         f"| OCF margin (TTM) | {pct(f.get('ocf_m'))} | Operating cash flow / sales |",
         f"| FCF margin (TTM) | {pct(f.get('fcf_m'))} | Free cash flow (OCF minus capital spending) / sales |",
         f"| Capex (% of sales, TTM) | {pct(f.get('capex_m'))} | Capital spending / sales |",
         f"| CapEx / D&A | {pct(f.get('capex_da'))} | Capital spending / depreciation and amortization, TTM (150% means 1.5x) |",
         f"| SBC (% of sales, TTM) | {pct(f.get('sbc_m'))} | Stock-based compensation / sales (dash where not broken out) |",
         f"| FCF margin (last 5 FY) | {hist} | Free cash flow / sales, each fiscal year |",
         f"| Share count change (YoY) | {sc} | Basic weighted shares, latest period vs a year earlier |",
         f"| Debt / OCF | {dto} | Total debt (including leases) / TTM operating cash flow |",
         f"| Cash runway | {runway} | Cash and short-term investments / TTM free cash outflow, in years (n/a when FCF is positive) |",
         f"| Net debt or net cash | {netdebt} | Total debt minus cash and short-term investments, latest balance sheet; each shown in brackets |",
         "", "## Valuation", "",
         "| Figure | Value | Definition |", "|---|---|---|",
         f"| Price | {price} | Latest quote |",
         f"| EV/sales | {evs} | (Market cap + total debt - cash and short-term investments) / sales TTM, in USD |",
         f"| P/E | {pe} | Market cap / net income TTM, in USD (blank when net income is zero or negative) |",
         f"| 1-yr price change | {chg} | From stock-price-change |",
         f"| vs 52-week high | {pct(f.get('vs_high'))} | Price vs the 52-week high |",
         "", "## Revenue by segment", ""]
    if f["seg"]:
        L += [f"Fiscal year ended {f.get('seg_end') or f['seg_fy']} (prior year: fiscal {f['seg_prior_fy'] or '-'}), as the company reports its product segments.", "",
              "| Segment | Revenue | % of total | Prior FY | YoY |", "|---|---|---|---|---|"]
        for name, val, p, pv, yoy in f["seg"]:
            L.append(f"| {name} | {seg_amt(val, f.get('currency'))} | {pct(p)} | {seg_amt(pv, f.get('currency'))} | {pct(yoy)} |")
        L += ["", "Segment revenue is in the reporting currency."]
        if f.get("seg_cov") is not None and f["seg_cov"] < 0.9:
            L += ["", f"Incomplete: these segments add up to {f['seg_cov'] * 100:.0f}% of total revenue for the year, so FMP is missing part of the company's segments. % of total is against total revenue."]
    else:
        L.append("Not available from FMP.")
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{sym}_numbers.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    # The same figures as data, for watchlist_refresh.py to build the read tables from.
    vals = {}
    for line in L:
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == 3 and c[0] not in ("Figure", "Segment") and not c[0].startswith("---"):
            vals[c[0]] = c[1]
    vals["Description"] = f["description"] or "-"
    vals["Revenue by segment"] = "; ".join(
        f"{name} {seg_amt(val, f.get('currency'))} ({pct(p)} of total, {pct(yoy)} YoY)" for name, val, p, pv, yoy in f["seg"]
    ) + (f" (fiscal year ended {f.get('seg_end') or f['seg_fy']})" if f["seg"] else "") + (
        f" (incomplete: these segments add up to {f['seg_cov'] * 100:.0f}% of total revenue)"
        if f["seg"] and f.get("seg_cov") is not None and f["seg_cov"] < 0.9 else "") if f["seg"] else "-"
    with open(os.path.join(OUT, f"{sym}_figures.json"), "w", encoding="utf-8") as fh:
        json.dump(vals, fh, indent=1)


def main():
    syms = [s.upper() for s in sys.argv[1:]]
    if not syms or not KEY:
        print(__doc__)
        sys.exit(1)
    failed = []
    for s in syms:
        raw = fmp.fetch_all(s)
        if not raw:
            print(f"{s}: FAILED, missing statements")
            failed.append(s)
            continue
        prof = get("profile", {"symbol": s})
        chg = get("stock-price-change", {"symbol": s})
        f = figures(s, raw, prof[0] if isinstance(prof, list) and prof else {},
                    chg[0] if isinstance(chg, list) and chg else {})
        write(s, f)
        statements = {k: raw.get(k) for k in ("inc_a", "inc_q", "bal_a", "bal_q", "cf_a", "cf_q")}
        with open(os.path.join(OUT, f"{s}_statements.json"), "w", encoding="utf-8") as fh:
            json.dump(statements, fh)
        print(f"{s}: written")
    print(f"Done. {len(syms) - len(failed)} ok, failed: {', '.join(failed) or 'none'}")


if __name__ == "__main__":
    main()
