#!/usr/bin/env python3
"""
Watchlist 2.0, Step 2: staging.

Usage (from the repository root):
    python3 staging.py [--out DIR]

Reads descriptions.csv from DIR and stages it for all 12 sub-sectors at once. The sub-sectors' industries,
searches and paired terms, the term cleaning and the matching are copied word for word from the staging
script in prompts/AI Sub-Sector Shortlist Prompt (Shortlist 1).md, with one addition: the Chip design
search in processors.
  - a company in one of the sub-sector's industries is staged;
  - a company in another industry is staged if any search matches its description;
  - a paired term counts only if its context word also appears in the same description.

Outputs, in DIR:
  staged.csv              one row per staged company: its columns from descriptions.csv, the sub-sectors it
                          was staged in, and why for each (its industry, or the searches and terms that matched)
  staged_{subsector}.md   one per sub-sector: entries sorted by industry, then company name, each a tag
                          [SYMBOL | Company Name | Industry | matches] followed by the description
Prints the counts per sub-sector and in total. No API calls.
"""
import csv
import os
import re
import sys

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

# Copied word for word from the Shortlist 1 staging script, plus the Chip design search in processors.
SUBSECTORS = {
    "networking": {
        "industries": [
            "Communication Equipment", "Semiconductors", "Hardware, Equipment & Parts",
            "Computer Hardware", "Electrical Equipment & Parts", "Technology Distributors",
            "Telecommunications Services", "Engineering & Construction",
            "Information Technology Services",
        ],
        # A match counts on its own.
        "searches": [
            ("Optical and photonics", r"\boptical|\boptics\b|transceivers?|co-packaged|photonics?|pluggables?|\blasers?\b|VCSELs?|surface-emitting|\bmodulators?\b|wavelength[- ]division|\bWDM\b|\bROADMs?\b|transponders?|photodetectors?|photodiodes?|waveguides?|multiplexers?"),
            ("Networking equipment and protocols", r"\bnetworking\b|network infrastructure|network equipment|network switch(es)?|\bswitch(es|ing)?\b|\brouters?\b|ethernet|infiniband|nvlink|ualink|serdes|retimers?|\bDSP\b|digital signal process\w*|active electrical cables?|scale[- ](up|out|across)|\b(400|800)G\b|1\.6T|AI networking|data communications?|datacom|\bbandwidth\b"),
            ("Interconnect and hardware", r"interconnects?|backplanes?|\bracks?\b|\benclosures?\b|printed circuit boards?|\bPCBs?\b|cable assembl(y|ies)|sub-?assembl(y|ies)"),
            ("Data center and cloud customers", r"data cent(er|re)s?|datacenters?|hyperscal\w*|cloud services?\b|cloud computing"),
            ("Contract manufacturing", r"electronics? manufacturing|manufacturing services|\bEMS\b|contract manufactur\w*"),
            ("Component parts", r"capacitors?|resistors?|microprocessors?|memory modules?|inverters?"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [
            (r"\bfib(er|re)s?\b", r"network|data cent|broadband|communications|telecom|optic"),
            (r"\bcables?\b|cabling", r"data cent|fib(er|re)|ethernet|high-speed|optical"),
            (r"\bcopper\b", r"cable|interconnect|connectivity|data cent|high-speed"),
            (r"connectors?", r"high-speed|data cent|fib(er|re)|optical|server|ethernet"),
        ],
    },
    "power": {
        "industries": [
            "Oil & Gas Midstream", "Oil & Gas Exploration & Production", "Oil & Gas Integrated",
            "Oil & Gas Equipment & Services", "Oil & Gas Drilling", "Renewable Utilities", "Solar",
            "Independent Power Producers", "Uranium", "Regulated Electric", "Diversified Utilities",
        ],
        # A match counts on its own.
        "searches": [
            ("Natural gas supply chain", r"\bmidstream\b|gas gathering|gas processing|compressor stations?|natural gas liquids|\bNGLs?\b|\bLNG\b|liquefaction|natural gas pipelines?|gas pipelines?|transmission pipelines?|fractionation|gathering,? (and |&)?processing|processing,? (and |&)?gathering|natural gas"),
            ("Nuclear", r"\bnuclear\b|small modular|\buranium\b"),
            ("Geothermal", r"geothermal"),
            ("Solar", r"\bsolar (power|energy|farms?|modules?|panels?|projects?)|photovoltaic"),
            ("Storage", r"energy storage|battery storage|utility-scale"),
            ("Batteries", r"lithium[- ]ion|\bLFP\b|solid[- ]state batter(y|ies)|battery cells?|\bbatter(y|ies)\b.{0,80}(grid|stationary|utility|data cent|energy storage|power plant)|(grid|stationary|utility|data cent|energy storage|power plant).{0,80}\bbatter(y|ies)\b"),
            ("Generation", r"megawatts?|gigawatts?|\bMW\b|\bGW\b|independent power producers?|recovered energy|on-?site (power|generation)|behind[- ]the[- ]meter"),
            ("Grid", r"power grid|interconnection (queue|request)s?|transmission lines?|electric transmission|grid (connection|interconnection)|power (constraints?|availability|infrastructure|shortages?)"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "electrical": {
        "industries": [
            "Electrical Equipment & Parts", "Industrial - Machinery", "Engineering & Construction",
            "Industrial - Distribution", "Industrial - Specialties",
        ],
        # A match counts on its own.
        "searches": [
            ("Transformers and switchgear", r"power transformers?|distribution transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|substation packages?|control room substations?|\bHVDC\b"),
            ("Power distribution", r"power distribution|power quality|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|electrical (apparatus|equipment|enclosures?)|wiring devices|prefabricated (electrical|power)"),
            ("Backup and conversion", r"uninterruptible power|backup power|standby (power|generators?)|backup generators?|power conversion|solid[- ]state transformers?|\b800 ?V\b|DC-DC"),
            ("Data center electrical", r"data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?|power infrastructure)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "wafers": {
        "industries": [
            "Semiconductors", "Hardware, Equipment & Parts",
        ],
        # A match counts on its own.
        "searches": [
            ("Wafers and fabs", r"\bwafers?\b|\bTSMC\b|semiconductor (foundr(y|ies)|fabs?|fabrication)|foundry services|wafer foundr(y|ies)|sole[- ]source|single[- ]source"),
            ("Advanced packaging", r"advanced packaging|chip[- ]on[- ]wafer|CoWoS|2\.5D|3D (chip )?packag\w*|3D integration|heterogeneous integration|semiconductor packaging|packaging and test\w*|assembly and test|OSAT|outsourced semiconductor|flip[- ]chip|ball grid array|\bBGA\b|chip[- ]scale|stacked die|back-?grinding|wafer[- ](bumping|probing|level)"),
            ("Equipment", r"semiconductor (capital )?equipment|extreme ultraviolet|\bEUV\b|lithograph(y|ic)|photomasks?|reticles?|photoresists?|wafer[- ](inspection|cleaning|processing|metrology|handling)|atomic layer deposition|chemical vapor deposition|\bCVD\b|\bALD\b|deposition (equipment|systems?|technolog\w*)|etch(ing)? (systems?|equipment)"),
            ("Materials", r"microcontamination|semiconductor[^.]{0,80}specialty (gases|chemicals)|specialty (gases|chemicals)[^.]{0,80}semiconductor"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "cooling": {
        "industries": [
            "Industrial - Machinery", "Electrical Equipment & Parts", "Construction Materials",
            "Engineering & Construction", "Industrial - Distribution", "Industrial - Specialties",
        ],
        # A match counts on its own.
        "searches": [
            ("Liquid and immersion", r"liquid[- ]cool\w*|immersion cool\w*|direct[- ]to[- ]chip|cold plates?|coolant distribution|\bCDUs?\b|\bcoolants?\b"),
            ("Data center cooling", r"data ?cent(er|re)s? (cooling|thermal)|(cooling|thermal)[^.]{0,60}data ?cent(er|re)s?|data ?cent(er|re)s?[^.]{0,60}(cooling|thermal)"),
            ("Air cooling and HVAC", r"air[- ]cool\w*|\bHVAC(R)?\b|\bchillers?\b|cooling towers?|air handl\w+|computer room air|\bCRAC\b|\bCRAH\b|refrigeration"),
            ("Heat rejection and thermal management", r"heat (rejection|exchangers?|transfer|dissipation|removal)|thermal (management|control|solutions?)|rack density|power density"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "data": {
        "industries": [
            "Software - Application", "Software - Infrastructure", "Software - Services",
            "Information Technology Services", "Financial - Data & Stock Exchanges",
            "Medical - Healthcare Information Services", "Internet Content & Information",
            "Advertising Agencies", "Consulting Services", "Publishing",
        ],
        # A match counts on its own.
        "searches": [
            ("Vertical software", r"vertical(-specific)? (software|saas|cloud|solutions?|platforms?)|\bvertical SaaS\b|industry[- ]specific|domain[- ]specific|system of record|\bERP\b|enterprise resource planning|practice management|case management|records management|property management|student information|electronic health records?|(software|platform|solutions?) (for|serving) (the )?(public sector|state and local|government|hospitality|healthcare|legal|real estate|education|construction|insurance|banks?|credit unions?|financial institutions)"),
            ("Data providers", r"proprietary (data|datasets?|content|databases?|insights?)|data providers?|data (and|&) analytics|analytics (and|&) data|information services|(credit|consumer|market|business|financial|industry|real-world|transaction|merchant|sports) (data|intelligence|information)|data (products?|licens\w+|subscriptions?|feeds?)|licens\w+ (of )?(its |our )?data"),
            ("Databases and data platforms", r"database (platform|software|management|service|as a service|technology|systems?)|\bDBaaS\b|\bNoSQL\b|\bSQL\b|vector database|knowledge graphs?|data warehouse|data lakes?|lakehouse|data platform|data cloud|data management|data integration|data governance|data quality|data catalog|data pipelines?|data engineering|master data|data lineage|\bETL\b|retrieval[- ]augmented|semantic search|embeddings?|\bRAG\b|data readiness|(agent|AI)[- ]ready"),
            ("Platforms and networks", r"first-party data|(user|customer|consumer|member|audience|behavioral|location|sensor|telematics) data|customer data platform|transaction processing|payments? network|advertising (platform|solutions|network)|ad inventory|(online|digital|two-sided) marketplaces?|marketplace (platform|connecting)|connected (vehicles?|cars?)|telematics|fleet data|network of (users|merchants|members|customers)"),
            ("Data preparation", r"training data|human feedback|\bRLHF\b|data (labeling|labelling|annotation|cleansing|cleaning|preparation)|synthetic data|expert (network|contributors?)"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "trust": {
        "industries": [
            "Software - Infrastructure", "Software - Application", "Information Technology Services",
            "Communication Equipment", "Consulting Services", "Internet Content & Information",
        ],
        # A match counts on its own.
        "searches": [
            ("Identity", r"non-human identit(y|ies)|machine identit(y|ies)|identity (and access|management|security|governance|verification|platform|provider)|\bIAM\b|privileged access|secrets management|access management|zero[- ]trust|single sign-on|multi-?factor|digital identity|identity theft|fraud (prevention|detection)|authentication"),
            ("Security", r"cyber-?security (platform|software|solutions?|products?|services|company|provider|vendor)|endpoint (security|protection|detection)|threat (detection|intelligence|protection|hunting)|prompt injection|guardrails|(data|application|cloud|network|email|web) security|security (platform|operations|posture)|\bSIEM\b|vulnerabilit(y|ies)|firewalls?|ransomware|managed detection"),
            ("Observability", r"observability|application performance|\bAPM\b|log management|\btelemetry\b|\bAIOps\b|monitoring (and|&) (analytics|observability)"),
            ("Governance and cost controls", r"data governance|AI governance|\bGRC\b|governance,? risk|risk (and|&) compliance|compliance (platform|software|management|automation)|policy (management|enforcement)|audit (trail|logging)|spend (limits?|management|controls?)|cloud cost|\bFinOps\b|cost (management|optimization|visibility)|usage metering|metered|API gateways?|(agent|AI|LLM) gateways?"),
            ("Clouds", r"Amazon Web Services|\bAWS\b|Google Cloud|\bAzure\b|Alibaba Cloud|cloud computing (solutions|services)"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "runtime": {
        "industries": [
            "Software - Infrastructure", "Software - Application", "Information Technology Services",
            "Internet Content & Information",
        ],
        # A match counts on its own.
        "searches": [
            ("Agents and runtime", r"agentic|agent (runtime|harness|platform|framework|infrastructure|orchestration)|(AI|autonomous|software) agents?|\bruntime\b|stateful|sandbox\w*|long-running|durable execution|\borchestration\b"),
            ("Inference and routing", r"\binference\b|model (serving|routing|hosting)|\bvLLM\b|SGLang|TensorRT|\bLLMs?\b|large language models?|foundation models?|route\w* (requests|traffic|workloads)|load balanc\w+|API (management|gateway)s?|\bMLOps\b|machine learning (platform|operations)"),
            ("Clouds and edge", r"serverless|edge (computing|cloud|network|platform|compute)|GPU (cloud|as a service|capacity|clusters?)|AI (cloud|infrastructure|compute)|neocloud|Amazon Web Services|\bAWS\b|Google Cloud|\bAzure\b|Alibaba Cloud|cloud computing (solutions|services)|public cloud|private cloud|hybrid cloud|data cent(er|re) (services|operator)|colocation|Infrastructure as a Service|\bIaaS\b|bare[- ]metal|virtual (servers?|machines?)|managed hosting|web hosting|cloud hosting|GPU (and CPU )?compute|compute (workloads|resources|capacity)|\bKubernetes\b|content delivery networks?|\bCDNs?\b"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "processors": {
        "industries": [
            "Semiconductors", "Internet Content & Information",
        ],
        # A match counts on its own.
        "searches": [
            ("Accelerators and chips", r"\bGPUs?\b|\bTPUs?\b|\bASICs?\b|\bXPUs?\b|custom (silicon|chips?|processors?)|merchant silicon|accelerated comput\w+|accelerated data cent(er|re)|high-performance accelerators?|AI (chips?|accelerators?|processors?|silicon|servers?|compute)|wafer-scale|\bNPUs?\b|neural processing|\bFPGAs?\b|semi-?custom|customer-specific|Blackwell|Trainium|Inferentia|\bMaia\b|\bMTIA\b|\bInstinct\b|\bJetson\b|\bGaudi\b|mixed fleets?|rack[- ]scale"),
            ("CPUs", r"\bCPUs?\b|server (CPUs?|processors?)|\bmicroprocessors?\b|\bXeon\b|\bEPYC\b|Graviton|Arm-based|Arm Holdings|system[- ]on[- ]chip|\bSoCs?\b|high[- ]performance comput\w+|\bHPC\b|agentic CPU|CPU-to-GPU"),
            ("Software around the accelerator", r"\bCUDA\b|\bROCm\b|\bcompilers?\b|\bkernels?\b|serving frameworks?|software (stack|ecosystem) for (AI|GPU)"),
            ("Chip design", r"electronic design automation|\bEDA\b|chip (design|verification)|\bIC design"),  # added in Watchlist 2.0
            ("Hyperscalers", r"Amazon Web Services|\bAWS\b|Google Cloud|\bAzure\b|Alibaba Cloud|Intelligent Cloud|cloud computing (solutions|services)"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "racks": {
        "industries": [
            "Computer Hardware", "Hardware, Equipment & Parts", "Electrical Equipment & Parts",
            "Communication Equipment", "Technology Distributors",
        ],
        # A match counts on its own.
        "searches": [
            ("Servers and rack systems", r"\bAI servers?\b|rack[- ]scale|rack[- ]level|rack[- ]?mount\w*|rack-mountable|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|racks? (and|&) (servers?|enclosures?)|sub-?racks?|blade servers?|BladeSystem|hyperscale (servers?|infrastructure)"),
            ("Servers", r"\bservers?\b"),
            ("Enclosures", r"(server|network|electronic|telecom\w*|data ?cent(er|re)|rack|cabinet)s? enclosures?|enclosures?,? (cabinets?|racks?)|(plastic|metal|custom) (and (plastic|metal) )?enclosures?|enclosure fabrication|\benclosures?, cabinets?"),
            ("Manufacturing and integration", r"electronics? manufacturing|electronic manufacturing|\bEMS\b|systems? assembly|configure[- ]to[- ]order|build[- ]to[- ]order|mechanical integration|\bburn-in\b|box[- ]build|rack integration"),
            ("High-performance computing", r"\bHPC\b|high[- ]performance comput\w+"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "memory": {
        "industries": [
            "Semiconductors", "Computer Hardware",
        ],
        # A match counts on its own.
        "searches": [
            ("Memory chips", r"\bHBM\d?E?\b|high[- ]bandwidth memory|\bDRAM\b|dynamic random[- ]access memory|\bNAND\b|\bNOR (flash|memory)|\bDDR[3-6]\b|\bLPDDR\w*|\bGDDR\w*|\bDIMMs?\b|\bNVDIMMs?\b"),
            ("Flash and SSDs", r"flash (memory|storage|drives?|-based|chips?|devices?)|solid[- ]state (drives?|storage)|\bSSDs?\b"),
            ("Memory products", r"memory (chips?|devices?|products?|modules?|subsystems?|solutions?|semiconductors?|technolog\w+|manufacturers?|makers?|suppliers?)|semiconductor memory|storage class memory|non-?volatile memory|persistent memory"),
            ("Memory bottleneck", r"\bCXL\b|compute express link|KV cache|memory bandwidth|memory wall|context memory|memory.{0,60}(allocation|constrain\w*|shortages?|tight|lead times?|pricing|supply|capacity)|(allocation|constrain\w*|shortages?|tight|lead times?).{0,60}memory"),
            ("Memory test and stacking", r"memory (test\w*|customers?|fabs?|production)|3D NAND|\bTSVs?\b|through[- ]silicon vias?|hybrid bonding|thermo-?compression|wafer[- ]to[- ]wafer|die[- ]to[- ]wafer|probe cards?|stacked (die|memory)|memory stack\w*"),
            ("Equipment", r"semiconductor (capital )?equipment|semiconductor (processing|fabrication|manufacturing|device manufactur\w+) (equipment|systems?|tools?|process\w*)|wafer fab\w*"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
    "tools": {
        "industries": [
            "Software - Application", "Software - Infrastructure", "Software - Services",
            "Information Technology Services", "Financial - Data & Stock Exchanges",
            "Internet Content & Information", "Consulting Services",
        ],
        # A match counts on its own.
        "searches": [
            ("Protocols", r"\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|\bx402\b|\bUCP\b|NLWeb|WebMCP|(agent|AI|LLM) gateways?|agentic (commerce|payments?)"),
            ("APIs", r"application programming interfaces?|\bAPI (management|gateway|platform|first)\b|\bopen APIs\b|(developers?|integrat\w+|connect\w*|build\w*).{0,60}\bAPIs?\b|\bAPIs?\b.{0,60}(developers?|integrat\w+|endpoints?)|developer (platform|tools|ecosystem|portal)|software development kits?|\bSDKs?\b"),
            ("Integration", r"integration (platform|software)|\biPaaS\b|integration platform as a service|workflow automation|data integration|enterprise application integration|middleware"),
            ("Systems of record", r"systems? of record|\bERP\b|enterprise resource planning|\bCRM\b|customer relationship management|human capital management|\bHCM\b|\bpayroll\b|core (banking|processing)"),
            ("Access to data and services", r"search (API|engine)s?|identity (verification|provider|platform|management)|data (feeds?|APIs?)|market data|credit (data|reports?)|\bCPaaS\b|communications platform as a service|messaging (API|platform)"),
            ("Payments", r"payment (network|processing|processor)s?|payments? (platform|solutions?|services)|merchant (acquir\w+|services)"),
        ],
        # A match counts only if a context word also appears in the same description.
        "paired": [],
    },
}


# Copied word for word from the Shortlist 1 staging script.
def clean(term):
    term = re.sub(r"\s+", " ", term.lower()).strip()
    for ch in "[]|;/":
        term = term.replace(ch, "")
    return term


def match(S, desc):
    """The Shortlist 1 matching, word for word: the tag groups for one description in one sub-sector."""
    searches = [(n, re.compile(p, re.I)) for n, p in S["searches"]]
    paired = [(re.compile(p, re.I), re.compile(c, re.I)) for p, c in S["paired"]]
    groups = []
    for name, rx in searches:
        terms = []
        for m in rx.finditer(desc):
            t = clean(m.group(0))
            if t and t not in terms:
                terms.append(t)
        if terms:
            groups.append(f"{name}: {'; '.join(terms[:8])}")
    terms = []
    for rx, ctx in paired:
        if ctx.search(desc):
            for m in rx.finditer(desc):
                t = clean(m.group(0))
                if t and t not in terms:
                    terms.append(t)
    if terms:
        groups.append(f"Paired terms: {'; '.join(terms[:8])}")
    return groups


def main():
    args = sys.argv[1:]
    out_dir = args[args.index("--out") + 1] if "--out" in args else OUT_DIR
    src = os.path.join(out_dir, "descriptions.csv")
    if not os.path.exists(src):
        sys.exit(f"Not found: {src}. Run descriptions.py first.")
    with open(src, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    by_symbol = {}  # symbol -> list of (subsector, why)
    print(f"Companies in descriptions.csv: {len(rows):,}\n")
    print(f"{'Sub-sector':<12} {'staged':>7} {'industries':>11} {'searches':>9}")
    for sub, S in SUBSECTORS.items():
        staged = []
        for row in rows:
            desc = re.sub(r"\s+", " ", row["description"] or "").strip()
            groups = match(S, desc)
            core = row["industry"] in S["industries"]
            if core or groups:
                tag = " | ".join([row["symbol"], row["company_name"], row["industry"], " / ".join(groups) or "no match"])
                staged.append((row["industry"], row["company_name"], core, f"[{tag}] {desc}\n\n"))
                why = " / ".join((["industry"] if core else []) + groups)
                by_symbol.setdefault(row["symbol"], []).append((sub, why))
        staged.sort(key=lambda s: (s[0], s[1]))
        with open(os.path.join(out_dir, f"staged_{sub}.md"), "w", encoding="utf-8") as out:
            for _, _, _, entry in staged:
                out.write(entry)
        n_core = sum(1 for s in staged if s[2])
        print(f"{sub:<12} {len(staged):>7} {n_core:>11} {len(staged) - n_core:>9}")

    cols = list(rows[0].keys()) if rows else ["symbol", "company_name", "industry", "description"]
    with open(os.path.join(out_dir, "staged.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols + ["subsectors", "why"])
        for row in rows:
            if row["symbol"] in by_symbol:
                subs = by_symbol[row["symbol"]]
                w.writerow([row[c] for c in cols] + [", ".join(s for s, _ in subs),
                                                     " | ".join(f"{s}: {why}" for s, why in subs)])
    print(f"\nCompanies staged in at least one sub-sector: {len(by_symbol):,} of {len(rows):,}")
    print(f"Saved to: {out_dir}")


if __name__ == "__main__":
    main()
