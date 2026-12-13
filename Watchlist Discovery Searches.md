# Watchlist Discovery Searches

**Final, approved searches for the AI Role filing step.** Decisions and reasons are in `Watchlist Discovery Working.md`.

## Detail

- One search per physical sub-sector. Processors, Racks, Memory, Wafers, Networking, Cooling, Power and Electrical each run only for companies in that sub-sector.
- Five digital searches: Models and Inference, Runtime, Trust, Tools and Data. A company in any digital sub-sector (runtime, trust, tools, data) runs all five.
- A company in both physical and digital sub-sectors runs all five digital searches plus its own physical ones.
- No other searches run.
- Window 250 for every search. Each side of a match keeps half of it (about 125 characters), widened to whole sentences.
- Gate: a match that fits its search's gate pattern in full counts only if the context regex appears within about two sentences either side (three ". " boundaries back and forward). Matches that don't fit the gate pattern always count.
- Each passage is labeled with the filing and the searches that found it.
- The script block replaces everything from `WINDOW = 0.5` through `CONTEXT = ...` in the AI Watchlist copy of `watchlist_filings.py`. The rest of the copy must:
  - drop the `ALWAYS` searches;
  - remove duplicate search names, since several digital sub-sectors map to the same five searches.

## Script block

```python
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
```
