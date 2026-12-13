#!/usr/bin/env python3
"""
AI Role: filings script.

Usage (from the repository root):
    python3 "AI Watchlist/Watchlist 2.0/ai_role_filings.py" SYMBOL=subsector,subsector [SYMBOL=...] [--out DIR]
    e.g. MU=memory  GOOG=data,processors,runtime,tools,trust

For each company: fetches its latest annual report (10-K, 20-F or 40-F) and latest 10-Q from SEC EDGAR
(either one alone is enough), reads the revenue tables from each filing's XBRL tags, runs the company's
sub-sector searches, and writes {SYMBOL}_filings.md with two sections: Revenue breakdown, then Filing
passages (each filing in document order, every passage tagged). A company with none of these filings
gets one line: the No SEC filings flag.

Self-contained: needs nothing else from the repository. Default output folder: AI Watchlist/Watchlist 2.0/output.
"""

import json
import os
import re
import sys
import time
import urllib.request
from datetime import date
from html.parser import HTMLParser

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(REPO, "AI Watchlist", "Watchlist 2.0", "output")

# ---------------------------------------------------------------------------
# SEC download
# ---------------------------------------------------------------------------

USER_AGENT = "GL Research research@example.com"
SEC_DELAY = 0.2   # SEC asks for at most 10 requests a second
ANNUAL_FORMS = ["10-K", "20-F", "40-F"]
NO_FILINGS = "No SEC filings: no 10-K, 10-Q, 20-F or 40-F found."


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
    Either one alone is enough. An empty list means the company is flagged NO_FILINGS."""
    cik = get_cik(symbol)
    if not cik:
        return []
    recent = sec_get(f"https://data.sec.gov/submissions/CIK{cik}.json", as_json=True).get("filings", {}).get("recent", {})
    cols = ["form", "filingDate", "reportDate", "accessionNumber", "primaryDocument"]
    n = len(recent.get("form", []))
    filings = [{c: (recent.get(c, []) + [""] * n)[i] for c in cols} for i in range(n)]
    out = []
    for forms in (ANNUAL_FORMS, ["10-Q"]):
        found = [f for f in filings if f["form"] in forms and f["primaryDocument"]]
        if found:
            d = max(found, key=lambda f: f["filingDate"])
            url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{d['accessionNumber'].replace('-', '')}/{d['primaryDocument']}"
            out.append((d["form"], d["filingDate"], d["reportDate"] or "", sec_get(url)))
    return out


# ---------------------------------------------------------------------------
# Searches (AI Role Components.md, Searches)
# ---------------------------------------------------------------------------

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

# ---------------------------------------------------------------------------
# Revenue breakdown (AI Role Components.md, Revenue breakdown; the FMP part is in the FMP script)
# ---------------------------------------------------------------------------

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

# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def searches_for(subsectors):
    names = []
    for s in subsectors:
        for n in SUBSECTOR_SEARCHES.get(s, []):
            if n not in names:
                names.append(n)
    return names


def company_file(symbol, subsectors):
    docs = fetch_filings(symbol)
    if not docs:
        return [NO_FILINGS, ""]
    names = searches_for(subsectors)
    revenue = ["## Revenue breakdown", "", REVENUE_NOTE, ""]
    passages_out = ["## Filing passages", "",
                    f"Sub-sectors: {', '.join(subsectors) or 'none given'}. Searches: {', '.join(names) or 'none'}.", ""]
    for form, filed, period, html in docs:
        revenue += ["#" + line if line.startswith("## ") else line for line in filing_revenue(form, html)]
        ps = passages(html_to_text(html), names)
        words = sum(len(p.split()) for _, _, p in ps)
        passages_out += [f"### {form} (filed {filed}, period {period or 'unknown'}): {len(ps)} passages, {words:,} words", ""]
        for searches, terms, p in ps:
            passages_out += [f"{tag(form, period, searches, terms)} {p}", ""]
    return revenue + passages_out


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
    os.makedirs(out_dir, exist_ok=True)
    for arg in args:
        symbol, _, subs = arg.partition("=")
        symbol = symbol.strip().upper()
        subsectors = [s.strip().lower() for s in subs.split(",") if s.strip()]
        unknown = [s for s in subsectors if s not in SUBSECTOR_SEARCHES]
        if unknown:
            print(f"{symbol}: unknown sub-sectors {unknown}; skipped")
            continue
        try:
            lines = company_file(symbol, subsectors)
        except Exception as e:
            print(f"{symbol}: FAILED, {type(e).__name__}: {e}")
            continue
        with open(os.path.join(out_dir, f"{symbol}_filings.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        print(f"{symbol}: {'flagged, ' + NO_FILINGS if lines[0] == NO_FILINGS else 'written'}")


if __name__ == "__main__":
    main()
