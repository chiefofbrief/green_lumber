# Watchlist Discovery Searches

**Final, approved patterns for the AI Role filing searches.** The final test has not run yet. If it changes anything, this file is updated.

Decisions, reasons and test results are in `Watchlist Discovery Working.md`.

## Rules

- Physical companies run only their own sub-sectors' searches.
- Digital companies run all five digital searches.
- Companies in both run all five digital searches plus their own physical ones.
- Sub-sector to search: processors → Processors; racks → Racks; memory → Memory; wafers → Wafers; networking → Networking; cooling → Cooling; power → Power; electrical → Electrical; runtime, trust, tools, data → the five digital searches.
- Each passage is labeled with the search that found it.
- Window 250 for every search. The script halves it, then widens to whole sentences. CAP and SNAP stay as in `watchlist_filings.py`.
- Gate: a match that fits the search's gate pattern as a whole counts only if the context regex appears within about two sentences either side (three ". " boundaries back and forward, as in `watchlist_filings.py`). Matches that don't fit the gate pattern always count.
- No other searches run.

## Context regex

```
\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|generative|\binference\b|large language|\bLLMs?\b|machine learning|\bHPC\b|high[- ]performance comput|agentic|AI agents?|neural|model training|co-locat|large loads?|OpenAI|Anthropic|Microsoft|\bMeta\b|Google|Amazon
```

## Physical searches

### Processors

Pattern:
```
\bTPUs?\b|\bXPUs?\b|custom silicon|accelerators?|accelerated comput|(AI|inference|data ?cent(er|re)) (chips?|processors?|silicon)|\bGPUs?\b|\bchips?\b|\bASICs?\b|\bCPUs?\b|\bNPUs?\b|\bFPGAs?\b
```
Gate:
```
\bGPUs?\b|\bchips?\b|\bASICs?\b|\bCPUs?\b|\bNPUs?\b|\bFPGAs?\b
```

### Racks

Pattern:
```
\bAI servers?\b|rack[- ]scale|rack[- ]level|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|hyperscale (servers?|infrastructure)|(server|network|data ?cent(er|re)|rack)s? enclosures?|\bservers?\b|\bracks?\b
```
Gate:
```
\bservers?\b|\bracks?\b
```

### Memory

Pattern:
```
\bHBM\d*E?\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\b(LP)?DDR\dX?\b|\bSSDs?\b|\bflash\b|hard disk drives?|\bHDDs?\b|\bCXL\b|KV cache|memory bandwidth
```
Gate:
```
\bDRAM\b|\bNAND\b|\b(LP)?DDR\dX?\b|\bSSDs?\b|\bflash\b|hard disk drives?|\bHDDs?\b
```

### Wafers

Pattern:
```
wafer fab equipment|\bWFE\b|\bwafers?\b|foundr(y|ies)|advanced packaging|2\.5D|3D packaging|hybrid bonding|leading[- ]edge|lithography|\bEUV\b
```
Gate:
```
wafer fab equipment|\bWFE\b|\bwafers?\b|foundr(y|ies)|advanced packaging|leading[- ]edge|lithography|\bEUV\b
```

### Networking

Pattern:
```
optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|UALink|\bAECs?\b|active electrical cables?|\bcopper\b|pluggables?|scale[- ](up|out|across)|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking|switch(es|ing)? (chips?|silicon)|\bNICs?\b|\bDPUs?\b|retimers?
```
Gate:
```
optical|transceivers?|\blasers?\b|Ethernet|\bcopper\b|scale[- ](up|out|across)|\bNICs?\b
```

### Cooling

Pattern:
```
liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|cold plates?|\bCDUs?\b|direct-to-chip|immersion cooling|heat rejection|thermal management|rack density|power density|chillers?|air handl(ers?|ing units?)|data ?cent(er|re)s? (cooling|thermal|HVAC)
```
Gate:
```
liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|heat rejection|thermal management|power density|chillers?|air handl(ers?|ing units?)
```

### Power

Pattern:
```
natural gas|gas turbines?|behind-the-meter|on-site (power|generation)|grid (connection|interconnection)|power (constraint|availability|infrastructure|shortage)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|\bsolar\b|batter(y|ies)|fuel cells?|power purchase agreements?|\bPPAs?\b
```
Gate:
```
natural gas|gas turbines?|grid (connection|interconnection)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|\bsolar\b|batter(y|ies)|fuel cells?|power purchase agreements?|\bPPAs?\b
```

### Electrical

Pattern:
```
power transformers?|distribution transformers?|solid[- ]state transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|uninterruptible power|backup power|power conversion|power delivery|rectifiers?|DC-DC|\b800 ?V\b|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?|data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?|data ?cent(er|re) (construction|capacity|buildout|build-out|development)|powered shell|colocation
```
Gate:
```
power transformers?|distribution transformers?|solid[- ]state transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|uninterruptible power|backup power|power conversion|power delivery|rectifiers?|DC-DC|\b800 ?V\b|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?
```

## Digital searches

### Models and Inference

Pattern:
```
\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)
```
Gate:
```
usage-based pricing|consumption-based pricing
```

### Runtime

Pattern:
```
agentic|\bagents?\b.{0,80}(\bAI\b|LLM|autonomous)|(\bAI\b|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|(agent|model) harness|stateful|agent memory|\bGPUs?\b|(model|inference) rout(ing|ers?)
```
Gate:
```
runtime|orchestration|stateful|\bGPUs?\b
```

### Trust

Pattern:
```
non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?)|(\bAI\b|agents?).{0,100}(governance|observability)|secrets management|AI security|secur(e|ing) AI
```
Gate:
```
privileged access|guardrails
```

### Tools

Pattern:
```
\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|WebMCP|universal commerce protocol|agent gateways?|agentic commerce|API management|integration platform
```
Gate:
```
API management|integration platform
```

### Data

Pattern:
```
proprietary (data|datasets?|models?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|proprietary.{0,60}(\bAI\b|machine learning|\bLLMs?\b)|vector databases?|knowledge graphs?|data licensing|licens(e|ing) (of )?(our |its )?data|retrieval[- ]augmented|\bRAG\b
```
Gate:
```
domain-specific|system of record
```
