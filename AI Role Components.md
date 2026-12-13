# AI Role Components

**Final, approved components of the AI Role scripts.** Decisions and reasons are in `Watchlist Discovery Working.md`.

## Filing fetch

### Detail

- Fetch the company's latest annual report (10-K, 20-F or 40-F) and latest 10-Q from the last 18 months; if there are none, flag it "No SEC filings."
- The annual report and the 10-Q are looked for separately, so either one alone is enough.
- Uses the existing EDGAR helpers in `sec_filings.py`, unchanged.
- Returns each filing's raw HTML: the revenue breakdown reads its XBRL tags, and the searches read `sec.html_to_text(html)`.

### Script block

```python
import os, sys
from datetime import date, timedelta

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts", "stock scripts"))
import sec_filings as sec  # noqa: E402  (existing EDGAR helpers, unchanged)

ANNUAL_FORMS = ["10-K", "20-F", "40-F"]
MAX_AGE_DAYS = 548   # 18 months
NO_FILINGS = "No SEC filings: no 10-K, 10-Q, 20-F or 40-F in the last 18 months."


def fetch_filings(symbol):
    """The latest annual report and the latest 10-Q filed in the last 18 months, as [(form, filed, period, html)].
    An empty list means the company is flagged NO_FILINGS."""
    cik = sec.get_cik(symbol)
    if not cik:
        return []
    filings = sec.parse_filings(sec.sec_get(f"https://data.sec.gov/submissions/CIK{cik}.json", as_json=True))
    cutoff = (date.today() - timedelta(days=MAX_AGE_DAYS)).isoformat()
    recent = [f for f in filings if f["doc"] and f["filingDate"] >= cutoff]
    out = []
    for forms in (ANNUAL_FORMS, ["10-Q"]):
        found = [f for f in recent if f["form"] in forms]
        if found:
            d = max(found, key=lambda f: f["filingDate"])
            html = sec.sec_get(sec.doc_url(cik, d["accession"], d["doc"]))
            out.append((d["form"], d["filingDate"], d["reportDate"] or "", html))
    return out
```

## Searches

### Detail

- One search per physical sub-sector. Processors, Racks, Memory, Wafers, Networking, Cooling, Power and Electrical each run only for companies in that sub-sector.
- Five digital searches: Models and Inference, Runtime, Trust, Tools and Data. A company in any digital sub-sector (runtime, trust, tools, data) runs all five.
- A company in both physical and digital sub-sectors runs all five digital searches plus its own physical ones.
- No other searches run.
- Window 250 for every search. Each side of a match keeps half of it (about 125 characters), widened to whole sentences.
- Gate: a match that fits its search's gate pattern in full counts only if the context regex appears within about two sentences either side (three ". " boundaries back and forward). Matches that don't fit the gate pattern always count.
- Each passage starts with a tag in square brackets: the form and period end, the searches that found it, and the terms that matched (lower case, first 8 different terms, each cut to 40 characters, as in the deep dive), e.g. `[10-K, period ended 2026-01-31 | Processors; Racks | gpus; ai servers]`.
- The script block replaces everything from `WINDOW = 0.5` through `CONTEXT = ...`, and the `passages()` function, in the AI Watchlist copy of `watchlist_filings.py`. Its `passages()` returns each passage's searches, matched terms and text; `tag()` writes the tag. The rest of the copy must:
  - drop the `ALWAYS` searches;
  - remove duplicate search names, since several digital sub-sectors map to the same five searches.

### Script block

```python
import re

WINDOW = 0.5   # each side of a match keeps this share of the search's window
CAP = 2000     # max characters per passage
SNAP = 600     # max characters a passage is widened to reach a sentence boundary

# name: (pattern, window in characters; the script halves it)
S = {
    "Processors": (r"\bTPUs?\b|\bXPUs?\b|custom silicon|accelerators?|accelerated comput|(AI|inference|data ?cent(er|re)) (chips?|processors?|silicon)|\bGPUs?\b|\bchips?\b|\bASICs?\b|\bCPUs?\b|\bNPUs?\b|\bFPGAs?\b", 250),
    "Racks": (r"\bAI servers?\b|rack[- ]scale|rack[- ]level|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|hyperscale (servers?|infrastructure)|(server|network|data ?cent(er|re)|rack)s? enclosures?|\bservers?\b|\bracks?\b", 250),
    "Memory": (r"\bHBM\d*E?\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\b(LP)?DDR\dX?\b|\bSSDs?\b|\bflash\b|hard disk drives?|\bHDDs?\b|\bCXL\b|KV cache|memory bandwidth", 250),
    "Wafers": (r"wafer fab equipment|\bWFE\b|\bwafers?\b|foundr(y|ies)|advanced packaging|2\.5D|3D packaging|hybrid bonding|leading[- ]edge|lithography|\bEUV\b", 250),
    "Networking": (r"optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|UALink|\bAECs?\b|active electrical cables?|\bcopper\b|pluggables?|scale[- ](up|out|across)|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking|switch(es|ing)? (chips?|silicon)|\bNICs?\b|\bDPUs?\b|retimers?", 250),
    "Cooling": (r"liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|cold plates?|\bCDUs?\b|direct-to-chip|immersion cooling|heat rejection|thermal management|rack density|power density|chillers?|air handl(ers?|ing units?)|data ?cent(er|re)s? (cooling|thermal|HVAC)", 250),
    "Power": (r"natural gas|gas turbines?|behind-the-meter|on-site (power|generation)|grid (connection|interconnection)|power (constraint|availability|infrastructure|shortage)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|\bsolar\b|batter(y|ies)|fuel cells?|power purchase agreements?|\bPPAs?\b", 250),
    "Electrical": (r"power transformers?|distribution transformers?|solid[- ]state transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|uninterruptible power|backup power|power conversion|power delivery|rectifiers?|DC-DC|\b800 ?V\b|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?|data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?|data ?cent(er|re) (construction|capacity|buildout|build-out|development)|powered shell|colocation", 250),
    "Models and Inference": (r"\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)", 250),
    "Runtime": (r"agentic|\bagents?\b.{0,80}(\bAI\b|LLM|autonomous)|(\bAI\b|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|(agent|model) harness|stateful|agent memory|\bGPUs?\b|(model|inference) rout(ing|ers?)", 250),
    "Trust": (r"non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?)|(\bAI\b|agents?).{0,100}(governance|observability)|secrets management|AI security|secur(e|ing) AI", 250),
    "Tools": (r"\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|WebMCP|universal commerce protocol|agent gateways?|agentic commerce|API management|integration platform", 250),
    "Data": (r"proprietary (data|datasets?|models?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|proprietary.{0,60}(\bAI\b|machine learning|\bLLMs?\b)|vector databases?|knowledge graphs?|data licensing|licens(e|ing) (of )?(our |its )?data|retrieval[- ]augmented|\bRAG\b", 250),
}

DIGITAL = ["Models and Inference", "Runtime", "Trust", "Tools", "Data"]
SUBSECTOR_SEARCHES = {
    "processors": ["Processors"],
    "racks": ["Racks"],
    "memory": ["Memory"],
    "wafers": ["Wafers"],
    "networking": ["Networking"],
    "cooling": ["Cooling"],
    "power": ["Power"],
    "electrical": ["Electrical"],
    "runtime": DIGITAL,
    "trust": DIGITAL,
    "tools": DIGITAL,
    "data": DIGITAL,
}

# A match on a gated term counts only when CONTEXT appears within two sentences of it.
GATED = {
    "Processors": r"\bGPUs?\b|\bchips?\b|\bASICs?\b|\bCPUs?\b|\bNPUs?\b|\bFPGAs?\b",
    "Racks": r"\bservers?\b|\bracks?\b",
    "Memory": r"\bDRAM\b|\bNAND\b|\b(LP)?DDR\dX?\b|\bSSDs?\b|\bflash\b|hard disk drives?|\bHDDs?\b",
    "Wafers": r"wafer fab equipment|\bWFE\b|\bwafers?\b|foundr(y|ies)|advanced packaging|leading[- ]edge|lithography|\bEUV\b",
    "Networking": r"optical|transceivers?|\blasers?\b|Ethernet|\bcopper\b|scale[- ](up|out|across)|\bNICs?\b",
    "Cooling": r"liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|heat rejection|thermal management|power density|chillers?|air handl(ers?|ing units?)",
    "Power": r"natural gas|gas turbines?|grid (connection|interconnection)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|\bsolar\b|batter(y|ies)|fuel cells?|power purchase agreements?|\bPPAs?\b",
    "Electrical": r"power transformers?|distribution transformers?|solid[- ]state transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|uninterruptible power|backup power|power conversion|power delivery|rectifiers?|DC-DC|\b800 ?V\b|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?",
    "Models and Inference": r"usage-based pricing|consumption-based pricing",
    "Runtime": r"runtime|orchestration|stateful|\bGPUs?\b",
    "Trust": r"privileged access|guardrails",
    "Tools": r"API management|integration platform",
    "Data": r"domain-specific|system of record",
}
CONTEXT = r"\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|generative|\binference\b|large language|\bLLMs?\b|machine learning|\bHPC\b|high[- ]performance comput|agentic|AI agents?|neural|model training|co-locat|large loads?|OpenAI|Anthropic|Microsoft|\bMeta\b|Google|Amazon"


def _term(match):
    """A matched term as the tag shows it: lower case, no brackets, bars or semicolons, at most 40 characters."""
    term = re.sub(r"\s+", " ", match.lower()).strip()
    for ch in "[]|;":
        term = term.replace(ch, "")
    return term[:40]


def _gate_passes(t, m):
    """True if CONTEXT appears within three '. ' boundaries before and after the match."""
    a = m.start()
    for _ in range(3):
        a = t.rfind(". ", 0, a)
        if a < 0:
            break
    a = max(a, 0)
    b = m.end()
    for _ in range(3):
        nb = t.find(". ", b + 1)
        if nb < 0:
            b = len(t)
            break
        b = nb
    return bool(re.search(CONTEXT, t[a:b], re.I))


def passages(text, names):
    """[(searches, terms, passage)] for one filing, in document order."""
    t = re.sub(r"\s+", " ", text)
    hits = []
    for name in names:
        pat, w = S[name]
        w = int(w * WINDOW)
        gate = GATED.get(name)
        for m in re.finditer(pat, t, re.I):
            if gate and re.fullmatch(gate, m.group(0), re.I) and not _gate_passes(t, m):
                continue
            s, e = max(0, m.start() - w), min(len(t), m.end() + w)
            # Widen to whole sentences, unless the sentence boundary is more than SNAP characters away.
            sb = t.rfind(". ", 0, s)
            if sb >= 0 and s - sb <= SNAP:
                s = sb + 2
            se = t.find(". ", e)
            if 0 <= se and se - e <= SNAP:
                e = se + 1
            hits.append((s, e, name, _term(m.group(0))))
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
            searches = [n for n in S if any(h[2] == n for h in inside)]
            terms = list(dict.fromkeys(h[3] for h in inside if h[3]))[:8]
            out.append((searches, terms, t[a:e].strip()))
            a = e
    return out


def tag(form, period, searches, terms):
    """The tag that starts each passage, e.g. [10-K, period ended 2026-01-31 | Processors; Racks | gpus; ai servers]."""
    return f"[{form}, period ended {period or 'unknown'} | {'; '.join(searches)} | {'; '.join(terms)}]"
```

## Revenue breakdown

### Detail

- Source: the inline XBRL tags in each filing (the latest annual filing and, for US filers, the latest 10-Q). It reads the same download as the searches: the script keeps each filing's raw HTML before converting it to text, and passes it to `filing_revenue(form, html)`.
- Revenue: the standard revenue tags only (US GAAP and IFRS), in the order listed in `REVENUE_TAGS`.
- Breakdowns: by segment, product (or service) and market, and pairs of them (such as segment x product). The "operating segments" label only marks a segment figure and is ignored. A figure with any other label (geography, customers, timing, acquisitions and so on) is left out.
- Periods: every period the filing tags that has a company total: years from the annual filing; the quarter and year-to-date from the 10-Q.
- Each cell: revenue in millions, its % of the company total for that period, and growth against the same-length period a year earlier. Growth uses two figures from the same filing, so restated segments are compared with restated figures. No growth when the earlier figure is missing, zero or negative.
- Names: the tag names made readable (for example "AI Optimized Servers And Networking").
- The script writes `REVENUE_NOTE` once above the section.
- FMP: `fmp_revenue(symbol, api_key, filing_year_end)` adds FMP's annual product breakdown for the last three fiscal years, as a check on the filing figures. `api_key` comes from the `FMP_API_KEY` environment variable; `filing_year_end` is the end date of the filing's latest annual period, or None for a company with no SEC filing.
  - Values only, no % or growth: FMP does not restate earlier years when segments change.
  - Skipped when FMP's latest year ends more than 400 days before the filing's latest annual period, or more than 548 days before today when there is no filing.
  - Annual only: quarterly segment data needs a higher FMP plan.

### Script block

```python
import json, os, re, urllib.request
from datetime import date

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
        text = re.sub(r"<[^>]+>", "", m.group(2)).replace(",", "")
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
                if labels:
                    cell += f" · {r[1] / rows[((), *p)][1] * 100:.0f}%"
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
```

## News

### Detail

- Source: FMP stock news (`/stable/news/stock`). FMP gives each article's title, source, URL, date and a short excerpt (usually 25 to 55 words), not the full text.
- Period: the last 13 weeks (about 3 months), one request per 7-day window, so news is spread across the whole period. Each request asks for FMP's maximum of 250 articles, so the filter sees every article in the week.
- Filter: an article is kept if its title or excerpt has one of the AI terms (`NEWS_TERMS`) or one of the names of the major AI labs, hyperscalers and chip makers (`NEWS_NAMES`).
  - Own-name rule: for a company on that list, its own names do not count for its own news (they appear in every article about it). Other names and the AI terms still do. The table is `OWN_NAMES`.
  - No sub-sector searches: the excerpts are too short for them, and in testing they added one weak article.
- Kept: up to 4 matching articles per week, newest first; at most 52 articles (about 2,600 words). A quiet week keeps every match. An article that appears in two weeks is kept once.
- Each article shows its date, title, source, URL and excerpt.
- `fetch_news(symbol, api_key)` returns the kept articles and the number of failed weekly requests; `news_markdown(articles, weeks_failed)` writes the section. `api_key` comes from the `FMP_API_KEY` environment variable.
- Companies with no SEC filings get little from news (one AI article in three months at ATEYY in testing). That is handled with the open item on those companies, not here.

### Script block

```python
import json, re, time, urllib.parse, urllib.request
from datetime import date, timedelta

NEWS_URL = "https://financialmodelingprep.com/stable/news/stock"
NEWS_WEEKS = 13          # about 3 months, one request per 7-day window
NEWS_PER_WEEK = 4        # AI-related articles kept per week, newest first
NEWS_FETCH_LIMIT = 250   # FMP's maximum per request, so the filter sees every article in the week
NEWS_TERMS = (r"\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|generative|"
              r"\binference\b|large language|\bLLMs?\b|machine learning|\bHPC\b|high[- ]performance comput|agentic|"
              r"AI agents?|neural|model training|co-locat|large loads?")
NEWS_NAMES = ["OpenAI", "Anthropic", r"\bxAI\b", "Microsoft", "Azure", "Amazon", r"\bAWS\b", "Google", "Alphabet",
              r"\bMeta\b", "Oracle", "CoreWeave", "Nvidia", "Broadcom", r"\bAMD\b"]
# A named company's own names do not count for its own news (they appear in every article about it).
OWN_NAMES = {"GOOG": ["Google", "Alphabet"], "GOOGL": ["Google", "Alphabet"], "MSFT": ["Microsoft", "Azure"],
             "AMZN": ["Amazon", r"\bAWS\b"], "META": [r"\bMeta\b"], "ORCL": ["Oracle"], "CRWV": ["CoreWeave"],
             "NVDA": ["Nvidia"], "AVGO": ["Broadcom"], "AMD": [r"\bAMD\b"]}


def fetch_news(symbol, api_key, today=None):
    """Up to NEWS_PER_WEEK AI-related FMP articles for each of the last NEWS_WEEKS weeks, newest first.
    Returns (articles, weeks_failed)."""
    today = today or date.today()
    names = [n for n in NEWS_NAMES if n not in OWN_NAMES.get(symbol.upper(), [])]
    pattern = re.compile(NEWS_TERMS + "|" + "|".join(names), re.I)
    kept, seen, failed = [], set(), 0
    for i in range(NEWS_WEEKS):
        to_d, from_d = today - timedelta(days=7 * i), today - timedelta(days=7 * (i + 1))
        q = urllib.parse.urlencode({"symbols": symbol, "from": from_d.isoformat(), "to": to_d.isoformat(),
                                    "limit": NEWS_FETCH_LIMIT, "apikey": api_key})
        try:
            with urllib.request.urlopen(f"{NEWS_URL}?{q}", timeout=60) as r:
                week = json.load(r)
        except Exception:
            failed += 1
            continue
        n = 0
        for a in sorted(week if isinstance(week, list) else [], key=lambda a: a.get("publishedDate", ""), reverse=True):
            if n == NEWS_PER_WEEK:
                break
            if a.get("url") in seen or not pattern.search(f"{a.get('title', '')}. {a.get('text', '')}"):
                continue
            seen.add(a.get("url"))
            kept.append(a)
            n += 1
        time.sleep(0.25)
    return kept, failed


def news_markdown(articles, weeks_failed=0):
    out = [f"News: FMP, last {NEWS_WEEKS} weeks, up to {NEWS_PER_WEEK} AI-related articles per week, newest first. "
           f"{len(articles)} articles." + (f" {weeks_failed} weekly requests failed." if weeks_failed else ""), ""]
    for a in articles:
        out.append(f"### {(a.get('publishedDate') or '')[:10]} | {a.get('title', 'Untitled')}")
        out.append(f"{a.get('publisher') or a.get('site') or 'Unknown source'} | {a.get('url', '')}")
        if a.get("text"):
            out.append(a["text"].strip())
        out.append("")
    return out
```
