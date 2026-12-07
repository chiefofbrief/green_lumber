# Extraction Searches Working

Working document for the search list in `AI Data Extraction Prompt.md`. Nothing in the prompt changes until this is final.

## Approach

- Keep every current term.
- Where a search matches a sub-sector in `AI Sub-Sectors.md`, use the sub-sector's name.
- Leave the searches that are not sub-sectors as they are.
- Make sure every sub-sector is covered: Racks and servers and Electrical equipment have no search of their own today.
- Use `AI Sub-Sectors.md` only to find gaps, and terms to add or refine.

Window is how many characters of text the script captures on each side of a match (2.5 times as many in earnings call transcripts).

## Searches

### 1. Business and Segments

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `(segment|end market)s? (consists?|comprised|include)|revenue by (segment|end market)|end market revenue|principal products|two (operating and )?reportable segments|\b(revenue|sales|operating|reportable|product|business)( and \w+)?\s+(segments?|categor(y|ies)|lines?|units?|divisions?)\b|our business (consists|is comprised|is organized|is divided)|we (operate|report) (in|through|as) (one|two|three|four|five|a single)|we are an? (leading |global |\w+ )?(provider|manufacturer|supplier|designer|developer)|disaggregation of revenue|products and services|## Description|\b(segments?|categor(y|ies)|end markets?|product lines?|products?)\b[^.%]{0,60}(represented|accounted for)[^.%]{0,40}\d`

### 2. AI Exposure, Revenue, and Customers

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `\bAI\b.{0,100}(revenue|demand|customers?|infrastructure|workloads?|servers?|programs?)|AI/ML|artificial intelligence|hyperscal(er|ers|e)|cloud service providers?|data cent(er|re)s?|largest customers?|customers?.{0,80}(accounted for|represented).{0,60}(%|percent)|top (10|ten) customers|customer concentration|segment customers include|digital[- ]native`

### 3a. Physical Infrastructure: Accelerators and Chips

- **Proposed name:** 3a. Physical Infrastructure: Processors (Accelerators)
- **Note:** Renamed: Processors in `AI Sub-Sectors.md`, accelerator side.
- **Window:** 400
- **Current terms:** `\bGPUs?\b|\bTPUs?\b|\bASICs?\b|\bXPUs?\b|custom silicon|merchant silicon|accelerators?|accelerated comput|AI servers?|rack-scale|\bracks?\b|\bsilicon\b|Blackwell|Rubin|Trainium|\bchips?\b|semiconductors?|mixed fleets?`
- **Proposed addition:** `CUDA|ROCm|compilers?|serving frameworks?` (the software around the accelerator, which `AI Sub-Sectors.md` says sets its performance)

### 3b. Physical Infrastructure: Memory

- **Proposed name:** unchanged
- **Note:** Same name.
- **Window:** 250
- **Current terms:** `\bHBM\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\bCXL\b|KV cache|memory bandwidth|flash storage|memory.{0,60}(allocation|constrain|shortage|tight|lead times?|pricing|supply|capacity)|(allocation|constrain|shortage|tight|lead times?).{0,60}memory`
- **Proposed addition:** change `\bHBM\b` to `\bHBM\d*E?\b` (refinement: `\bHBM\b` misses "HBM3E" and "HBM4" (tested))
- **Proposed addition:** `\b(LP)?DDR\d\b|\bSSDs?\b|memory tiers?|context memory` (DRAM and flash products, and the tiering the file describes)

### 3c. Physical Infrastructure: Wafers, Foundry, and Packaging

- **Proposed name:** 3c. Physical Infrastructure: Wafers and Advanced Packaging
- **Note:** Renamed to the sub-sector's name.
- **Window:** 250
- **Current terms:** `wafers?|foundr(y|ies)|TSMC|CoWoS|advanced packaging|2\.5D|3D packaging|sole[- ]source|single[- ]source|Amkor|leading[- ]edge`
- **Proposed addition:** `lithography|\bEUV\b|wafer fab equipment|\bWFE\b|semiconductor equipment` (the equipment and materials suppliers the file lists)

### 3d. Physical Infrastructure: Networking

- **Proposed name:** unchanged
- **Note:** Same name.
- **Window:** 400
- **Current terms:** `optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|NVLink|UALink|\bAEC\b|\bcopper\b|pluggables?|scale[- ]up|scale[- ]out|scale[- ]across|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking`
- **Proposed addition:** `\boptics\b|\bDSPs?\b|switch(es|ing)? (chips?|silicon)|\bNICs?\b|\bDPUs?\b` (refinement: "optical" misses "optics" (tested); DSP chips and switch chips are named in the file)

### 3e. Physical Infrastructure: CPUs

- **Proposed name:** 3e. Physical Infrastructure: Processors (CPUs)
- **Note:** Renamed: Processors in `AI Sub-Sectors.md`, CPU side.
- **Window:** 250
- **Current terms:** `\bCPUs?\b|server CPUs?|agentic CPU|\bXeon\b|\bEPYC\b|Graviton|Arm-based|CPU-to-GPU`

### 3f. Physical Infrastructure: Cooling

- **Proposed name:** unchanged
- **Note:** Same name.
- **Window:** 250
- **Current terms:** `liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|cold plates?|\bCDUs?\b|direct-to-chip|immersion cooling|heat rejection|thermal management|rack density|power density`
- **Proposed addition:** `chillers?|air handlers?|heat exchangers?|rear[- ]door` (the air-cooling equipment the file lists)

### 3g. Physical Infrastructure: Power

- **Proposed name:** unchanged
- **Note:** Same name. Its transformer and switchgear terms stay; Electrical Equipment (new, 3j) covers them too.
- **Window:** 250
- **Current terms:** `natural gas|gas turbines?|behind-the-meter|on-site (power|generation)|grid (connection|interconnection)|power (constraint|availability|infrastructure|shortage)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|transformers?|switchgear`
- **Proposed addition:** `pipelines?|midstream|gathering and processing|solar|batter(y|ies)|fuel cells?|small modular reactors?|\bSMRs?\b|power purchase agreements?|\bPPAs?\b` (the gas supply chain and the other sources the file lists)

### 3h. Physical Infrastructure: Data Center Buildout

- **Proposed name:** unchanged
- **Note:** Not a sub-sector. Unchanged.
- **Window:** 250
- **Current terms:** `data cent(er|re) (construction|capacity|delays?|buildout|build-out|development)|powered shell|colocation|time to power|permits?.{0,80}data cent|data cent.{0,80}permits?|capacity coming online|bought but not deployed|deployment delays`

### 4a. Digital Infrastructure: Models and Inference

- **Proposed name:** unchanged
- **Note:** Not a sub-sector (`AI Sub-Sectors.md` folds models into Data). Unchanged.
- **Window:** 150
- **Current terms:** `\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|quantization|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)`

### 4b. Digital Infrastructure: Agents, Runtime, and Orchestration

- **Proposed name:** 4b. Digital Infrastructure: Runtime and Agents
- **Note:** Renamed to lead with the sub-sector, Runtime. "Agents" stays because its terms also catch general mentions of agents.
- **Window:** 150
- **Current terms:** `agentic|\bagents?\b.{0,80}(\bAI\b|model|LLM|software|autonomous)|(\bAI\b|model|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|agent harness|harness.{0,40}(agent|model)|stateful|sandbox|agent memory|vector database|knowledge graph`
- **Proposed addition:** `vLLM|SGLang|TensorRT|long-running|(route|routing).{0,60}(models?|requests?)` (inference runtime software and statefulness, from the file)

### 4c. Digital Infrastructure: Trust and Security

- **Proposed name:** 4c. Digital Infrastructure: Trust
- **Note:** Renamed to the sub-sector's name. Security is one of Trust's four parts.
- **Window:** 250
- **Current terms:** `non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?|model)|(\bAI\b|agents?|model).{0,100}(governance|observability)`
- **Proposed addition:** `secrets management|spend (limits?|caps?|controls?)|agent identity` (identity and cost controls, from the file)

### 4d. Digital Infrastructure: Protocols and Tools

- **Proposed name:** 4d. Digital Infrastructure: Tools
- **Note:** Renamed to the sub-sector's name. Protocols are part of Tools.
- **Window:** 250
- **Current terms:** `\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|agent gateways?`
- **Proposed addition:** `\bUCP\b|WebMCP|agentic commerce|integration platform|\biPaaS\b|API management` (protocols, agent payments and the connective layer, from the file)

### 4e. Digital Infrastructure: Data and Proprietary IP

- **Proposed name:** 4e. Digital Infrastructure: Data
- **Note:** Renamed to the sub-sector's name. Proprietary data is what Data covers.
- **Window:** 150
- **Current terms:** `proprietary (data|datasets?|models?|algorithms?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|(intellectual property|\bIP\b|proprietary).{0,60}(\bAI\b|machine learning|training data|\bLLMs?\b)|(\bAI\b|machine learning|training data|\bLLMs?\b).{0,60}(intellectual property|\bIP\b|proprietary)`
- **Proposed addition:** `agent[- ]ready|data (cleaning|cleansing|quality|labeling|licensing)|licens(e|ing) (of )?(our |its )?data|retrieval|\bRAG\b` (making data usable and licensing it, from the file)

### 5. Physical AI

- **Proposed name:** unchanged
- **Note:** Not a sub-sector. Unchanged.
- **Window:** 250
- **Current terms:** `robots?|robotics|humanoid|actuators?|roller screws?|harmonic drive|rare[- ]earth|magnets?|motor controllers?|lidar|force sensors?|torque sensors?|machine vision|autonomous (vehicles?|systems?)|edge (AI|inference)|world models?|vision-action|warehouse automation|predictive maintenance`

### 6. Shortage, Pricing, and Backlog

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `(shortages?|lead times?|supply constraints?).{0,100}(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent)|(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent).{0,100}(shortages?|lead times?|supply constraints?)|sold out|on allocation|extended lead times?|supply[- ]constrained|capacity constrained|non-cancel(l)?able|price (increases?|decreases?)|pricing (power|actions?)|backlog|remaining performance obligations?|\bRPO\b|book-to-bill|design wins?|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?`

### 7. AI Investments

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)|capacity (expansion|addition|investment)|new (facility|facilities|plant|factory|campus|fab)|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield|bolt-on|tuck-in|joint venture|purchase (commitments?|obligations?).{0,80}(\$|billion|million)|(acquisitions?|acquired|acquire).{0,100}(\bAI\b|data cent|rack|networking|\bcompute\b|servers?)|(\bAI\b|data cent|rack|networking|\bcompute\b|servers?).{0,100}(acquisitions?|acquired|acquire)`

### 8. Funding for AI Investments

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `equity offerings?|public offerings?|capital raise|bought deal|follow-on|at-the-market|underwritten|proceeds from (the )?(issuance|offering)|net proceeds|common shares offered|underwriting agreement|senior notes|convertible (notes|debt)|(notes|bonds) offering|(amend|upsiz|increas|extend|refinanc|new).{0,100}(credit (facility|agreement)|revolver|term (a |b )?loan)|(credit (facility|agreement)|revolver|term (a |b )?loan).{0,100}(amend|upsiz|increas|extend|refinanc)|available liquidity|liquidity of|vendor financing|customer financing|customer (cash )?deposits|advance payments?|(customers?|suppliers?).{0,80}(equity investment|invest(s|ed|ing) in)|special purpose (vehicle|entity)|off-balance`

### 9. Management Commentary on AI

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `highest priority|no hesitation|we (are|remain|feel) (\w+ )?(confident|comfortable|disciplined|optimistic|excited)|(extremely|very|really) excited|head start|well[- ]positioned|early innings|just getting started|inflection|tailwinds?|momentum|conviction|(strong|good|improving) visibility|unprecedented|record (demand|levels|backlog)|prudent|appropriately hedged|conservative(ly)?|overbuild|oversupply|digestion|air pocket|capex (cuts?|reductions?)|(we are investing|our priority|our priorities|we are committed).{0,150}(\bAI\b|data cent|capacity|infrastructure)`

### 10. AI's Effect on the Financials

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `gross margin|operating margin|segment margin|margin (expansion|compression|pressure|accretive|dilutive)|inference costs?|cost to serve|compute costs?|AI revenue|AI-related revenue|AI (bookings|pipeline|run rate)|return on (investment|capital)|\bROIC\b|\bROI\b|payback|free cash flow.{0,120}(outlook|guidance|\$[0-9]|million|billion)|cash conversion|(generated|generating).{0,40}cash flow|working capital.{0,80}(inventory|build|support|investment)`

### 11. Growth Drivers and Outlook

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `(revenue|sales)s?\b.{0,60}\b(increased|decreased|grew|declined|rose|fell)\b|\b(increase|decrease|growth|decline) in (revenue|sales)|(primarily|mainly|largely) (due to|driven by|attributable to|as a result of)|driven (primarily |mainly )?by|partially offset|organic (growth|revenue)|new (programs?|customers?|contracts?|wins?)|ramp(ing)? (up|of)|addressable market|market opportunity|growth opportunit|\bguidance\b|(our|the|business|financial|revenue|market) outlook|we (expect|anticipate|project) (that )?(revenue|sales|growth|demand)|reaffirm|(next|coming|following) (quarter|fiscal year)`

### 12. Headwinds and Risks to Growth

- **Proposed name:** unchanged
- **Note:** Not a sub-sector search. Unchanged.
- **Window:** 400
- **Current terms:** `headwinds?|slowdown|softness|weakness|demand (pressure|softness|decline|reduction)|(pressure|downturn|decline|reduction|slowdown|delays?) (in|on|to) (demand|orders|spending|programs?)|macroeconomic|tariffs?|supply chain (disruption|constraint)|customer (delays?|cancell?ations?|push[- ]?outs?)|inventory (digestion|correction)|loss of (a |one |our )?(major |significant )?customer|reduc(e|tion)s? in (orders|demand|spending)`

## New searches for the gaps

### 3i. Physical Infrastructure: Racks and Servers

- **Why:** a sub-sector in `AI Sub-Sectors.md` with no search of its own. 3a already has `AI servers?`, `rack-scale` and `\bracks?\b`; they stay there too.
- **Window:** 250
- **Proposed terms:** `rack-scale|rack[- ]level|rack integration|server racks?|AI servers?|GPU servers?|liquid[- ]cooled racks?|contract manufactur(ing|ers?)|electronics manufacturing services|\bEMS\b|\bODMs?\b|original design manufactur(ing|ers?)|enclosures?|server assembly|\bL1[01]\b`

### 3j. Physical Infrastructure: Electrical Equipment

- **Why:** a sub-sector in `AI Sub-Sectors.md` with no search of its own. 3g Power already has `transformers?` and `switchgear`; they stay there too.
- **Window:** 250
- **Proposed terms:** `transformers?|switchgear|circuit breakers?|\bbreakers?\b|\bUPS\b|uninterruptible power|power distribution units?|\bPDUs?\b|busways?|800 ?V DC|\bHVDC\b|solid[- ]state transformers?|rectifiers?|DC-DC|power conversion|electrical (equipment|infrastructure|contractors?|systems)|prefabricated (electrical|power)|backup generators?|standby generators?`

## Open questions

- **Numbering.** The two new searches are numbered 3i and 3j so no existing number changes. Alternatively, renumber the physical searches to follow the order of `AI Sub-Sectors.md`.
- **4b's name.** "Runtime and Agents" or just "Runtime".
- **The apply script** repeats the 23 titles, so it is updated to the same 25 names when the searches are final.
