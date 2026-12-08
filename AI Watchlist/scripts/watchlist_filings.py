#!/usr/bin/env python3
"""
Filing passages for refreshing companies on the AI watchlist (earnings refreshes only).

Usage (from the repository root):
    python3 "AI Watchlist/scripts/watchlist_filings.py" SYMBOL [SYMBOL ...]

For each company, fetches its latest annual filing (10-K, or 20-F / 40-F for foreign
filers) and, for US filers, its latest 10-Q from SEC EDGAR, then runs a fixed set of
searches and writes the matching passages to AI Watchlist/scratch/{SYMBOL}_filings.md.
Each passage is labeled with the filing it came from and the searches that found it.
Nothing is filtered or judged: the file holds raw matches only.

Searches:
  - the company's own sub-sectors (from the summary table in AI Watchlist/Watchlist.md), named as
    in the AI Data Extraction prompt and using its terms, except terms that name a company's own
    core product (fuel cells, PPAs, contract manufacturing/EMS/ODM, heat exchangers, chillers,
    air handlers, semiconductor equipment, DSPs), which flood that company's filings, and the
    data center buildout downside terms (moratoriums, local opposition); racks and electrical
    keep the watchlist's own, narrower terms, with the extraction prompt's targeted additions.
    Broad terms that name a company's own core business (GATED below) count only with AI or
    data center context within two sentences;
  - business and segments (the segment-specific terms of extraction search 1), so AI Role has the
    full segment breakdown where FMP's segment data is incomplete;
  - customer concentration;
  - shortage, pricing and backlog (extraction search 6; "non-cancelable" only before orders,
    backlog or commitments, so lease wording doesn't match);
  - AI investments (extraction search 7; "joint venture" is gated like the broad terms);
  - customer deposits and advance payments (the deep dive's terms from extraction search 8).
Context around each match is half the extraction prompt's window, widened to whole sentences.

EDGAR fetching uses the existing script (scripts/stock scripts/sec_filings.py), unchanged.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(REPO, "AI Watchlist", "scratch")
WATCHLIST = os.path.join(REPO, "AI Watchlist", "Watchlist.md")
sys.path.insert(0, os.path.join(REPO, "scripts", "stock scripts"))

import sec_filings as sec  # noqa: E402

WINDOW = 0.5   # share of the extraction prompt's context window
CAP = 2000     # max characters per passage
SNAP = 600     # max characters a passage is widened to reach a sentence boundary

# name: (pattern, extraction window in characters)
S = {
    "Business and Segments": (r"revenue by (segment|end market)|disaggregation of revenue|(segment|end market)s? (consists?|comprised|include)|\b(segments?|end markets?|product lines?)\b[^.%]{0,60}(represented|accounted for)[^.%]{0,40}\d", 400),
    "Processors (Accelerators)": (r"\bGPUs?\b|\bTPUs?\b|\bASICs?\b|\bXPUs?\b|custom silicon|merchant silicon|accelerators?|accelerated comput|AI servers?|rack-scale|\bracks?\b|\bsilicon\b|Blackwell|Rubin|Trainium|\bchips?\b|semiconductors?|mixed fleets?|CUDA|ROCm", 400),
    "Processors (CPUs)": (r"\bCPUs?\b|server CPUs?|agentic CPU|\bXeon\b|\bEPYC\b|Graviton|Arm-based|CPU-to-GPU", 250),
    "Racks and Servers": (r"\bAI servers?\b|rack[- ]scale|rack[- ]level|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|hyperscale (servers?|infrastructure)|rack integration|(server|network|data ?cent(er|re)|rack)s? enclosures?", 250),
    "Memory": (r"\bHBM\d*E?\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\bCXL\b|KV cache|memory bandwidth|flash storage|memory.{0,60}(allocation|constrain|shortage|tight|lead times?|pricing|supply|capacity)|(allocation|constrain|shortage|tight|lead times?).{0,60}memory|\b(LP)?DDR\d\b|\bSSDs?\b|context memory", 250),
    "Wafers and Advanced Packaging": (r"wafers?|foundr(y|ies)|TSMC|CoWoS|advanced packaging|2\.5D|3D packaging|sole[- ]source|single[- ]source|Amkor|leading[- ]edge|lithography|\bEUV\b|wafer fab equipment|\bWFE\b", 250),
    "Networking": (r"optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|NVLink|UALink|\bAEC\b|\bcopper\b|pluggables?|scale[- ]up|scale[- ]out|scale[- ]across|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking|switch(es|ing)? (chips?|silicon)|\bNICs?\b|\bDPUs?\b", 400),
    "Cooling": (r"liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|cold plates?|\bCDUs?\b|direct-to-chip|immersion cooling|heat rejection|thermal management|rack density|power density", 250),
    "Power": (r"natural gas|gas turbines?|behind-the-meter|on-site (power|generation)|grid (connection|interconnection)|power (constraint|availability|infrastructure|shortage)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|transformers?|switchgear", 250),
    "Electrical Equipment": (r"power transformers?|distribution transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|uninterruptible power|backup power|power conversion|solid[- ]state transformers?|\b800 ?V\b|data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?|rectifiers?|DC-DC|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?", 250),
    "Data Center Buildout": (r"data cent(er|re) (construction|capacity|delays?|buildout|build-out|development)|powered shell|colocation|time to power|permits?.{0,80}data cent|data cent.{0,80}permits?|capacity coming online|bought but not deployed|deployment delays", 250),
    "Models and Inference": (r"\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|quantization|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)", 150),
    "Runtime": (r"agentic|\bagents?\b.{0,80}(\bAI\b|model|LLM|software|autonomous)|(\bAI\b|model|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|agent harness|harness.{0,40}(agent|model)|stateful|sandbox|agent memory", 150),
    "Trust": (r"non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?|model)|(\bAI\b|agents?|model).{0,100}(governance|observability)|secrets management", 250),
    "Tools": (r"\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|agent gateways?|agentic commerce|API management|integration platform", 250),
    "Data": (r"proprietary (data|datasets?|models?|algorithms?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|(intellectual property|\bIP\b|proprietary).{0,60}(\bAI\b|machine learning|training data|\bLLMs?\b)|(\bAI\b|machine learning|training data|\bLLMs?\b).{0,60}(intellectual property|\bIP\b|proprietary)|vector databases?|knowledge graphs?|data licensing|licens(e|ing) (of )?(our |its )?data|retrieval[- ]augmented|\bRAG\b", 150),
    "Customer Concentration": (r"customers?.{0,80}(accounted for|represented).{0,60}(%|percent)|top (10|ten) customers|customer concentration|largest customers?", 250),
    "Shortage, Pricing, and Backlog": (r"(shortages?|lead times?|supply constraints?).{0,100}(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent)|(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent).{0,100}(shortages?|lead times?|supply constraints?)|sold out|on allocation|extended lead times?|supply[- ]constrained|capacity constrained|non-cancel(l)?able (customer )?(orders?|backlog|commitments?)|price (increases?|decreases?)|pricing (power|actions?)|backlog|remaining performance obligations?|\bRPO\b|book-to-bill|design wins?|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?", 400),
    "Customer Deposits": (r"customer (cash )?deposits|customer advances?|advances? from customers|advance payments?", 250),
    "AI Investments": (r"(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)|capacity (expansion|addition|investment)|new (facility|facilities|plant|factory|campus|fab)|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield|bolt-on|tuck-in|joint venture|purchase (commitments?|obligations?).{0,80}(\$|billion|million)|(acquisitions?|acquired|acquire).{0,100}(\bAI\b|data cent|rack|networking|\bcompute\b|servers?)|(\bAI\b|data cent|rack|networking|\bcompute\b|servers?).{0,100}(acquisitions?|acquired|acquire)", 400),
}

SUBSECTOR_SEARCHES = {
    "processors": ["Processors (Accelerators)", "Processors (CPUs)"],
    "racks": ["Racks and Servers"],
    "memory": ["Memory"],
    "wafers": ["Wafers and Advanced Packaging"],
    "networking": ["Networking"],
    "cooling": ["Cooling"],
    "power": ["Power"],
    "electrical": ["Electrical Equipment", "Data Center Buildout"],
    "runtime": ["Models and Inference", "Runtime"],
    "trust": ["Trust"],
    "tools": ["Tools"],
    "data": ["Data"],
}
ALWAYS = ["Business and Segments", "Customer Concentration", "Shortage, Pricing, and Backlog", "AI Investments", "Customer Deposits"]

# Broad terms that name a company's own core business (a nuclear operator's "nuclear", a memory maker's "DRAM")
# match in nearly every paragraph of its filings. A match on one of these counts only when AI or data center
# context appears within two sentences of it.
GATED = {
    "Power": r"nuclear|natural gas|geothermal",
    "Memory": r"\bDRAM\b|\bNAND\b|\bSSDs?\b",
    "Processors (Accelerators)": r"\bGPUs?\b|accelerated comput|semiconductors?|\bchips?\b",
    "Networking": r"optical|Ethernet",
    "Cooling": r"thermal management",
    "AI Investments": r"joint venture",
}
CONTEXT = (r"\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|"
           r"generative|\binference\b|large language|\bLLMs?\b|machine learning")


def subsectors(sym):
    for line in open(WATCHLIST, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if c and c[0] == sym and len(c) > 2:
            return [x.strip().lower() for x in c[2].split(",") if x.strip()]
    return []


def passages(text, names):
    t = re.sub(r"\s+", " ", text)
    hits = []
    for name in names:
        pat, w = S[name]
        w = int(w * WINDOW)
        gate = GATED.get(name)
        for m in re.finditer(pat, t, re.I):
            if gate and re.fullmatch(gate, m.group(0), re.I):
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
                if not re.search(CONTEXT, t[a:b], re.I):
                    continue
            s, e = max(0, m.start() - w), min(len(t), m.end() + w)
            # Widen to whole sentences, unless the sentence boundary is more than SNAP characters away.
            sb = t.rfind(". ", 0, s)
            if sb >= 0 and s - sb <= SNAP:
                s = sb + 2
            se = t.find(". ", e)
            if 0 <= se and se - e <= SNAP:
                e = se + 1
            hits.append((s, e, name))
    hits.sort()
    regions = []
    for a, b, name in hits:
        if regions and a <= regions[-1][1]:
            regions[-1][1] = max(regions[-1][1], b)
            if name not in regions[-1][2]:
                regions[-1][2].append(name)
        else:
            regions.append([a, b, [name]])
    out = []
    for a, b, ns in regions:
        while a < b:
            e = min(b, a + CAP)
            if e < b:
                dot = t.rfind(". ", a, e)
                e = dot + 1 if dot > a + CAP // 2 else (t.rfind(" ", a, e) if t.rfind(" ", a, e) > a else e)
            out.append((ns, t[a:e].strip()))
            a = e
    return out


def fetch_texts(sym):
    cik = sec.get_cik(sym)
    if not cik:
        raise ValueError("could not resolve CIK")
    filings = sec.parse_filings(sec.sec_get(f"https://data.sec.gov/submissions/CIK{cik}.json", as_json=True))
    info = sec.detect_regime(filings)
    if not info:
        raise ValueError("no annual filing on EDGAR")
    docs = [info["annual"]]
    if info["periodic_form"]:
        pf = sec.latest_of(filings, info["periodic_form"])
        if pf:
            docs.append(pf)
    out = []
    for d in docs:
        html = sec.sec_get(sec.doc_url(cik, d["accession"], d["doc"]))
        out.append((d["form"], d["filingDate"], d.get("reportDate") or "", sec.html_to_text(html)))
    return out


def main():
    syms = [s.upper() for s in sys.argv[1:]]
    if not syms:
        print(__doc__)
        sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    for sym in syms:
        subs = subsectors(sym)
        names = [n for s in subs for n in SUBSECTOR_SEARCHES.get(s, [])] + ALWAYS
        try:
            docs = fetch_texts(sym)
        except Exception as e:
            print(f"{sym}: FAILED, {e}")
            continue
        L = [f"# {sym} filing passages", "",
             f"Sub-sectors: {', '.join(subs) or 'none found'}. Searches: {', '.join(names)}.",
             "Raw matches from the filings, unfiltered. The annual filing describes the business; "
             "the 10-Q has the most recent quarter.", ""]
        total = 0
        for form, filed, period, text in docs:
            ps = passages(text, names)
            words = sum(len(p.split()) for _, p in ps)
            total += words
            L += [f"## {form} (filed {filed}, period {period or '-'}): {len(ps)} passages, {words:,} words", ""]
            for ns, p in ps:
                L += [f"[{form} | {'; '.join(ns)}] {p}", ""]
        if len(docs) == 1:
            L += ["No 10-Q: this company files an annual report only (foreign or Canadian filer).", ""]
        with open(os.path.join(OUT, f"{sym}_filings.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(L))
        print(f"{sym}: {', '.join(d[0] for d in docs)}; {total:,} words")


if __name__ == "__main__":
    main()
