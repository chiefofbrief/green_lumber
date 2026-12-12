# Watchlist Discovery — Working Notes

**Status: in progress. We are designing one piece at a time.**
- Steps 1 to 3 are agreed.
- Step 4, the AI Role, is what we are working through now. We are settling its searches one sub-sector at a time.
- Everything after the AI Role is a tentative outline only. None of it is decided.
- Nothing has been built.

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

## Rules for building it
- Source files never change.
- Every script or prompt we change is copied into the AI Watchlist folder, and the copy is changed there.
- The AI Watchlist README must be updated to document each copy.
  - The screener documentation is substantial on its own, so this may need more than one README.
  - How to split the READMEs is still to be decided.

## Step 1: Screener (script, agreed)
- A copy of `large_actives_with_metrics.py`, run as it is, with two additions:
  - A 10% growth floor: a company passes if its trailing-year or latest-quarter sales growth is at least 10%.
  - Metrics that support the Financial status analysis and are not in the screener today. Which ones is to be discussed when we get to that step.
- The floor is applied before the percentiles are calculated, so percentiles rank only the companies that pass.
- Output: one CSV, about 970 companies on the November data.
- The exact output is to be confirmed: placeholder.
- A 15% floor was discussed and set aside for now.

## Step 2: Staging (script, agreed)
- A separate script from Step 1.
- It copies the industries, searches and paired terms from `AI Sub-Sector Shortlist Prompt (Shortlist 1).md` verbatim, for every sub-sector. Nothing is cut or changed.
- It runs over Step 1's CSV and stages every company that matches at least one sub-sector.
- Outputs:
  - **One master CSV.** One row per staged company. It keeps every screener column, and adds:
    - the sub-sectors it was staged in;
    - why it was staged in each one: the industry, or the searches and terms that matched.
  - **One reading file per sub-sector.** Each entry is a tag (symbol, name, industry, the searches and terms that matched) followed by the company's description. Entries are grouped by industry. No figures.
- It prints the counts.
- About 630 companies on the November data.

## Step 3: Description pass (model, agreed)
- One run per sub-sector, reading that sub-sector's reading file.
- The question: based on this sub-sector's section in `AI Sub-Sectors.md`, could this company be a fit?
  - The model reads the whole sub-sector section.
  - For digital companies, it infers the AI role, because descriptions rarely state it.
  - It may use its background knowledge as a supplement.
  - When uncertain, it keeps the company.
- Output: one picks file per sub-sector, listing each kept company with one to two complete sentences on why it fits.
- A script combines the picks files into one candidates CSV:
  - every staged company, marked kept or not kept;
  - the sub-sectors that kept it, with each reason;
  - the screener columns.
- The script checks the picks files: the line format, every symbol in the staged file, no duplicates.
- We live with whatever count comes out.
- Test: the six companies Shortlist 1 missed and that were later added by hand (KVYO, U, CDNS, SNPS, BRZE, DUOL) should be kept.

## Step 4: AI Role (in progress)
The question: is the company doing anything notable in AI? The companies that pass make up the AI universe.

**Agreed so far**
- The company's own filings are the source of truth for what it does.
- News is still useful as a supplement, for things that may not be in the filings.
- Earnings call transcripts are not used. The only source, Alpha Vantage, allows 25 calls a day.
- Filings are fetched in full. They are not split into sections, because filing formats vary too much to do it reliably.
- No cap on how much filing text a company can have.
- Any company listed on a US exchange that has SEC filings must have them fetched, or at least be flagged to come back to.
- The leverage is in the searches. Start from the searches the watchlist already has in `watchlist_filings.py`, and find the minimum set needed to establish the AI role:
  - what the company makes and what services it provides;
  - how much money it makes from them;
  - how that lines up with the AI sub-sectors.
- Not needed for the AI role: backlog, customer concentration, named customers, and similar detail.

**Searches: agreed so far**
- Use the sub-sector searches only.
- Dropped for the AI role: Customer Concentration, Shortage/Pricing/Backlog, Customer Deposits, Business and Segments, AI Investments.
  - Business and Segments added little except at CLS, and mostly repeated customer concentration.
  - AI Investments roughly doubled the text, mostly with growth information (capex) and noise. It belongs at the growth step.
- Digital: all the digital searches are run together for every digital company, kept segmented so each passage shows which search found it.
- Physical companies run only their own sub-sectors' searches. Running every physical search on VRT and CLS added noise and found no new sub-sectors.
- Companies in both physical and digital sub-sectors (GOOG, MSFT, AMZN, NVDA, CBRS) run all the digital searches plus their own physical ones.
- One window for every search: 250, unless there is a good reason for a different one. That is the value in the script's search list; the script halves it, so it keeps about 125 characters either side of a match, then widens to whole sentences.
- Company names are never search terms.
- Product names: cut in Processors. The lean is to cut them elsewhere too, unless there is a reason to keep one.
- The goal for each sub-sector: the leanest set of terms that shows what the company does, makes and sells in AI. Existing terms are context, not an anchor. Terms can be cut, refined, added or gated.
- A general search for every company: my recommendation was to skip it for now and revisit after the sub-sectors. Not decided.
- We go sub-sector by sub-sector, and test all the changes together at the end.

**Gate**
- A gated term only counts if a context term appears within about two sentences either side.
- Context terms: today's list, plus the additions agreed.
  - Today's list, from `watchlist_filings.py`:
    ```
    \bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|generative|\binference\b|large language|\bLLMs?\b|machine learning
    ```
  - Added: HPC, high-performance computing, agentic, AI agents, neural, model training, co-location (`co-locat`), large load, OpenAI, Anthropic, Microsoft, Meta, Google, Amazon.
  - The names never pull in text on their own. They only let a gated term count.
- "Accelerated computing" is not a context term, because it would pass its own gate. It is ungated instead.
- No rule to exclude a company's own name from the context terms.
- Known gate misses from testing:
  - AMD: "AMD Instinct GPU purchase milestones by OpenAI." OpenAI is now a context term.
  - CEG: the Meta Clinton deal and the Google 20-year power agreement. Meta and Google are now context terms.
  - MU: the revenue-by-technology table (DRAM, NAND). Accepted, because HBM is ungated and establishes the role.

**Sub-sector searches**

Processors (agreed). One merged search, window 250:
```
\bTPUs?\b|\bXPUs?\b|custom silicon|accelerators?|accelerated comput|AI (chips?|processors?|silicon)|\bGPUs?\b|\bchips?\b|\bASICs?\b|\bCPUs?\b|\bNPUs?\b|\bFPGAs?\b
```
- Gated: GPUs, chips, ASICs, CPUs, NPUs, FPGAs.
- Accelerated computing is no longer gated.
- Cut: product and software names (Blackwell, Rubin, Trainium, CUDA, ROCm, Xeon, EPYC, Graviton), Arm-based, semiconductors, racks, rack-scale, AI servers, silicon on its own, merchant silicon, mixed fleets, and the redundant CPU terms (server CPUs, agentic CPU, CPU-to-GPU).
  - Semiconductors added 686 words at AMD, all noise.
  - Racks and rack-scale added 1,039 words at AMD, all Helios rack-scale risk factors. AMD is in racks, so the Racks search covers them.
- Replaces today's two searches, Processors (Accelerators) and Processors (CPUs).

Racks (agreed). Window 250:
```
\bAI servers?\b|rack[- ]scale|rack[- ]level|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|hyperscale (servers?|infrastructure)|(server|network|data ?cent(er|re)|rack)s? enclosures?|\bservers?\b|\bracks?\b
```
- Gated: servers, racks.
- Added: servers and racks, both gated. Today's search is too narrow for server makers; SANM matched only "rack-scale."
- Cut: "rack integration," which the `rack (… integration …)` term already matches.

Memory (agreed). Window 250:
```
\bHBM\d*E?\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\b(LP)?DDR\d\b|\bSSDs?\b|\bflash\b|hard disk drives?|\bHDDs?\b|\bCXL\b|KV cache|memory bandwidth
```
- Gated: DRAM, NAND, DDR, SSDs, flash, hard disk drives, HDDs.
- HBM, high-bandwidth memory, CXL, KV cache and memory bandwidth stay ungated. They are data center terms, so a gate would only drop relevant text. At MU, HBM established the role after the gate dropped the DRAM and NAND revenue table.
- Cut:
  - The two shortage and pricing patterns. They describe supply and prices, not what the company makes. They added 603 and 290 words at MU.
  - "context memory." A recent, product-style phrase that matched nothing at MU. KV cache covers the idea.
- Changed: "flash storage" became gated "flash," to catch "all-flash" storage companies. Not yet tested.
- Added: gated hard disk drives and HDDs, for STX and WDC. This goes beyond the tiers in `AI Sub-Sectors.md`. Not yet tested.
- Bloat: DRAM, HBM and NAND are core terms for memory makers, so MU's file will stay large. We accept that.

Wafers and Advanced Packaging (agreed). Window 250:
```
wafer fab equipment|\bWFE\b|\bwafers?\b|foundr(y|ies)|advanced packaging|2\.5D|3D packaging|hybrid bonding|leading[- ]edge|lithography|\bEUV\b
```
- Gated: wafer fab equipment, WFE, wafers, foundry, foundries, advanced packaging, leading-edge, lithography, EUV. These are broad terms that name these companies' core business.
- Ungated: 2.5D, 3D packaging, hybrid bonding.
- Cut: TSMC and Amkor (company names), CoWoS (product name), sole-source and single-source (supply risk, not the role).
  - At TSM, "TSMC" alone brought in 11,358 of 15,676 words.
- Added: hybrid bonding, ungated. Not yet tested.
- Order fixed: "wafer fab equipment" now comes before "wafers," so the whole phrase can match.
- Gap left open: chip test equipment makers (TER, ATEYY, FORM, AEHR) may match little. Checked in the final test.

Networking (agreed). Window 250 (was 400):
```
optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|UALink|\bAECs?\b|active electrical cables?|\bcopper\b|pluggables?|scale[- ](up|out|across)|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking|switch(es|ing)? (chips?|silicon)|\bNICs?\b|\bDPUs?\b|retimers?
```
- Gated: optical, Ethernet, transceivers, lasers, copper, scale-up, scale-out, scale-across, NICs.
- Copper is gated, not cut. `AI Sub-Sectors.md` names copper cabling and connectors as a company group (APH, CRDO). The noise seen, VRT's copper hedging, has no AI context, so the gate drops it.
- Scale-up, scale-out and scale-across are gated rather than tightened, to keep out "scale up production."
- Cut: NVLink (NVIDIA's product name). UALink stays, as an open standard.
- Added: "active electrical cables" (CRDO) and retimers (ALAB), ungated. Not yet tested.
- DSPs stay out: they flood the filings of the companies that make them.
- Tested on COHR (approved test, Networking search only, latest 10-K and 10-Q): 5,293 words before, 2,652 after.
  - All 61 dropped matches were industrial, medical or scientific lasers, goodwill on the Lasers unit, supplier risk or an executive biography. The one NVLink sentence is still kept through other terms.
  - The after file establishes the role: optical transceivers for AI data centers, co-packaged optics, optical circuit switches, the NVIDIA supply agreement, and Datacenter & Communications revenue up 43% and 79%.
  - Remaining noise: the 10-K's list of defined terms, segment location lists, and a few passages repeated across the 10-K and 10-Q.
- AMD's earlier numbers: NICs 1,387 words, DPUs 1,290. No switch company has been tested.

Cooling (agreed). Window 250:
```
liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|cold plates?|\bCDUs?\b|direct-to-chip|immersion cooling|heat rejection|thermal management|rack density|power density|chillers?|air handl(ers?|ing units?)|data ?cent(er|re)s? (cooling|thermal|HVAC)
```
- Gated: liquid cooling, air cooling, coolants, heat rejection, thermal management, power density, chillers, air handlers. These are also used for buildings, vehicles, batteries and power electronics.
- Ungated: cold plates, CDUs, direct-to-chip, immersion cooling, rack density, and data center cooling, thermal or HVAC.
- Added: chillers and air handlers, gated. `AI Sub-Sectors.md` names them as air cooling products. The script had dropped them because they flood those companies' filings; the gate replaces that.
- Left out: heat exchangers and pumps (too broad).
- VRT (earlier test): 826 words, all product description.
- Tested on TT (approved test, Cooling search only, latest 10-K and 10-Q): 185 words before, 288 after. No bloat.
  - Trane's filings barely mention data centers: 4 times in the 10-K, all in its product list, and 6 in the 10-Q.
  - The after file shows the role thinly: data center HVAC and liquid cooling product lines, and the Stellar Energy ($553 million, "turnkey data center cooling solutions") and LiquidStack ("liquid cooling solutions for data centers") acquisitions.
  - The new search dropped nothing. It added the product list through gated chillers and air handlers.
- Added after the TT test: `data ?cent(er|re)s? (cooling|thermal|HVAC)`, ungated. It catches "turnkey data center cooling solutions" (Stellar Energy at TT), which the search missed.

Power (agreed). Window 250:
```
natural gas|gas turbines?|behind-the-meter|on-site (power|generation)|grid (connection|interconnection)|power (constraint|availability|infrastructure|shortage)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|\bsolar\b|batter(y|ies)|fuel cells?|power purchase agreements?|\bPPAs?\b
```
- Gated: natural gas, gas turbines, grid connection, grid interconnection, megawatts, gigawatts, GW, nuclear, geothermal, energy storage, solar, batteries, fuel cells, power purchase agreements, PPAs.
- Ungated: behind-the-meter, on-site power or generation, power constraint, availability, infrastructure or shortage.
- Energy storage is gated, not cut: it may be very relevant for a power company.
- Cut: transformers and switchgear. They belong to the Electrical search, which GEV, SMERY and PWR get anyway.
- Added, gated: PPAs (how generators' hyperscaler deals show up), fuel cells (BE's core product, dropped before because it floods), solar and batteries (named as power sources in `AI Sub-Sectors.md`).
- Tested on CEG (approved test, Power search only, the same 10-K and 10-Q as the earlier test): 2,224 words before, 2,400 after.
  - All 19 dropped matches were noise: glossary pages, the plant list, green bond categories, policy, a loan facility, and the sale of gas plants.
  - Newly kept, the deals that define the role: the Microsoft PPA to restart Crane, the Meta PPA for Clinton, the Google 20-year PPA ($4.3 billion, about 890 MW) and the 2,700 MW load-following agreement, the Amazon 690 MW PPA, co-location capital spending, and the data center growth paragraph. These come through because of the PPA terms and the new context terms (Microsoft, Meta, Google, Amazon, co-location, large load).
  - New noise, small: the "co-locat" context term also passes non-data center co-location (a solar and battery project contracted with PG&E), and a few nuclear passages near co-location wording (fuel supply, tax credits).

Electrical (agreed). Merges Electrical Equipment and Data Center Buildout into one search, run for electrical companies. Window 250:
```
power transformers?|distribution transformers?|solid[- ]state transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|uninterruptible power|backup power|power conversion|power delivery|rectifiers?|DC-DC|\b800 ?V\b|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?|data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?|data ?cent(er|re) (construction|capacity|buildout|build-out|development)|powered shell|colocation
```
- Gated: power transformers, distribution transformers, solid-state transformers, switchgear, switchboards, circuit breakers, modular substations, HVDC, power distribution, busways, busbars, uninterruptible power, backup power, power conversion, power delivery, rectifiers, DC-DC, 800 V, electrical equipment, electrical infrastructure, electrical contractors, prefabricated electrical or power, backup or standby generators. These products are also sold to utilities, factories, homes, aircraft and vehicles.
- Ungated: PDUs, the two patterns that already require "data center" nearby, data center construction, capacity, buildout or development, powered shell, colocation.
- Cut: Buildout's delay and permit terms (delays, time to power, permits, capacity coming online, bought but not deployed, deployment delays). They describe buildout risk, a growth question, and matched customers' risk factors at CLS.
- Added: power delivery, gated, for VICR and AEIS. Not yet tested.
- VRT (earlier test): Electrical Equipment 624 words and Buildout 306, all relevant.
- Tested on ETN (approved test, latest 10-K and 10-Q; today's two searches against the merged one): 2,010 words before, 1,236 after.
  - All 14 dropped matches were correct drops: revenue recognition, eMobility and vehicle power distribution, a Chinese transformer joint venture, and the acquisition accounting for Resilient (its data center purpose is kept in another passage).
  - The after file shows the role: strength in data center end markets drove organic growth, and acquisitions aimed at data centers (Fibrebond for hyperscale modular power, Boyd Thermal for liquid cooling "from the chip to the grid", NordicEPOD, Resilient's solid-state transformers for data centers).
  - Eaton's filings say "data center," not "AI."
  - Remaining noise: segment descriptions and a "megatrends" paragraph, repeated across the 10-K and 10-Q.
- Contractors (EME, FIX, IESC, MYRG, PWR) are untested. One goes in the final test.

Digital searches (agreed; final after the NOW and CRWD test). All five run for every digital company, each passage labeled with its search. Window 250 for all five (three were 150).

Models and Inference:
```
\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)
```
- Gated: usage-based pricing, consumption-based pricing (standard at many software companies, AI or not).
- Cut: quantization (rarely in filings; matched nothing).

Runtime:
```
agentic|\bagents?\b.{0,80}(\bAI\b|LLM|autonomous)|(\bAI\b|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|(agent|model) harness|stateful|agent memory|\bGPUs?\b|(model|inference) rout(ing|ers?)
```
- Gated: runtime, orchestration, stateful, GPUs.
- "model" and "software" dropped from the agent patterns, so insurance, sales and transfer agents and "business model" don't match.
- Cut: `harness.{0,40}(agent|model)` ("harness" is usually a verb) and sandbox ("AI regulatory sandboxes" pass any gate). "Agent harness" and "model harness" stay.
- Added: GPUs, gated, for cloud companies (DOCN, NET, NTNX, KC), and model or inference routing, ungated. Not yet tested.

Trust:
```
non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?)|(\bAI\b|agents?).{0,100}(governance|observability)|secrets management|AI security|secur(e|ing) AI
```
- Gated: privileged access (in every company's security risk factors), guardrails.
- "model" dropped from the governance and observability patterns ("governance model," "business model").
- Added: AI security, securing AI.

Tools:
```
\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|WebMCP|universal commerce protocol|agent gateways?|agentic commerce|API management|integration platform
```
- Gated: API management, integration platform.
- Protocol names stay: they are open standards, not products.
- Added: WebMCP and universal commerce protocol (spelled out; "UCP" is also a letter-of-credit rule).

Data:
```
proprietary (data|datasets?|models?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|proprietary.{0,60}(\bAI\b|machine learning|\bLLMs?\b)|vector databases?|knowledge graphs?|data licensing|licens(e|ing) (of )?(our |its )?data|retrieval[- ]augmented|\bRAG\b
```
- Gated: domain-specific, system of record.
- Cut: "proprietary algorithms" and the intellectual property ↔ AI patterns (mostly risk factors on who owns AI output). "Proprietary … AI" stays.
- AI-powered and AI-enabled stay, though they are the biggest digital source: for companies without agent products they may be the only signal.

Tested on NOW and CRWD (approved test, all five digital searches, latest 10-K and 10-Q):
- NOW: 3,041 words before, 3,442 after. CRWD: 2,242 before, 2,546 after. The growth comes from the wider window.
- NOW: the only drops were two intellectual property risk factors. The file is mostly product content: Now Assist and AI agents across each product line, AI Control Tower, AI governance, consumption pricing for AI, and the Logik.io, data.world and Moveworks acquisitions. Noise: one product sentence repeated four times, and a few general passages.
- CRWD: real drops were non-AI runtime security (Seraphic, runtime protection), a partner list and intellectual property risk factors. Other "drops" were the same sentences kept through a different term. Newly kept through "AI security": the AI Security Cloud, AI red-teaming services, and the Dreadnode acquisition. Also kept: Charlotte AI, AI Detection and Response, and the Fiddler Labs acquisition. Noise: about a fifth of the file, AI risk factors (EU AI Act, intellectual property), repeated in the 10-K and 10-Q.
- The gated GPUs and routing terms were not exercised. A cloud company (DOCN) goes in the final test.
- Verdict: keep all five searches exactly as tested. The cuts removed only noise, "AI security" recovered CRWD's core role, and the growth is the agreed window. The remaining noise is AI risk-factor text, which no term change can separate from product text.

**Exact gate patterns and context regex**

How the gate works (unchanged from `watchlist_filings.py`): a match counts only if the matched text, as a whole, fits the search's gate pattern and the context regex appears within about two sentences either side (the code looks back and forward over three ". " boundaries). Matches that don't fit the gate pattern always count.

Context regex, used by every gate:
```
\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|generative|\binference\b|large language|\bLLMs?\b|machine learning|\bHPC\b|high[- ]performance comput|agentic|AI agents?|neural|model training|co-locat|large loads?|OpenAI|Anthropic|Microsoft|\bMeta\b|Google|Amazon
```

Gate patterns, one per search:
```
Processors:            \bGPUs?\b|\bchips?\b|\bASICs?\b|\bCPUs?\b|\bNPUs?\b|\bFPGAs?\b
Racks:                 \bservers?\b|\bracks?\b
Memory:                \bDRAM\b|\bNAND\b|\b(LP)?DDR\d\b|\bSSDs?\b|\bflash\b|hard disk drives?|\bHDDs?\b
Wafers:                wafer fab equipment|\bWFE\b|\bwafers?\b|foundr(y|ies)|advanced packaging|leading[- ]edge|lithography|\bEUV\b
Networking:            optical|transceivers?|\blasers?\b|Ethernet|\bcopper\b|scale[- ](up|out|across)|\bNICs?\b
Cooling:               liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|heat rejection|thermal management|power density|chillers?|air handl(ers?|ing units?)
Power:                 natural gas|gas turbines?|grid (connection|interconnection)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|\bsolar\b|batter(y|ies)|fuel cells?|power purchase agreements?|\bPPAs?\b
Electrical:            power transformers?|distribution transformers?|solid[- ]state transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|uninterruptible power|backup power|power conversion|power delivery|rectifiers?|DC-DC|\b800 ?V\b|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?
Models and Inference:  usage-based pricing|consumption-based pricing
Runtime:               runtime|orchestration|stateful|\bGPUs?\b
Trust:                 privileged access|guardrails
Tools:                 API management|integration platform
Data:                  domain-specific|system of record
```
- The Networking, Cooling, Power, Electrical and digital gate patterns are the ones the tests ran. The Processors, Racks, Memory and Wafers patterns are written from the agreed gated-term lists and are first exercised in the final test.

**Which searches each company runs**
- Physical companies: their own sub-sectors' searches only.
- Digital companies: all five digital searches.
- Companies in both: all five digital searches plus their own physical ones.
- Sub-sector to search: processors → Processors; racks → Racks; memory → Memory; wafers → Wafers; networking → Networking; cooling → Cooling; power → Power; electrical → Electrical; runtime, trust, tools, data → the five digital searches.
- Window 250 for every search (the script halves it, then widens to whole sentences). CAP and SNAP stay as in `watchlist_filings.py`.
- None of the five searches every company gets today (Business and Segments, Customer Concentration, Shortage/Pricing/Backlog, AI Investments, Customer Deposits).

**Final test (documented; runs only when the user says so)**
- Purpose: test what hasn't been tested yet. Processors, Racks, Memory and Wafers changed but were never tested. Open gaps: chip testers, contractors, server makers, hyperscalers, gated GPUs and routing.
- Companies (9), with sub-sectors from `Watchlist.md` and the searches each runs after the change:
  - TSM (wafers): Wafers. Checks that cutting "TSMC" and the new gates remove the bloat (15,676 words before).
  - MU (memory): Memory. Checks the cut shortage and pricing terms and gated DDR and flash.
  - AMD (processors, racks, networking): Processors, Racks, Networking. Checks the merged Processors search.
  - DELL (racks, networking): Racks, Networking. Checks whether gated "servers" bloats a server maker.
  - TER (wafers, memory): Wafers, Memory. The chip-tester gap.
  - EME (electrical, cooling): Electrical, Cooling. The contractor gap.
  - DOCN (runtime): all five digital searches. Checks gated GPUs and model routing.
  - KVYO (data, tools): all five digital searches. Before and after for a known company.
  - GOOG (data, processors, runtime, tools, trust): all five digital searches plus Processors. Checks whether "Google" as a context term lets every gated term through.
- Before: today's searches for each company's own sub-sectors, exactly as `watchlist_filings.py` defines them (today's patterns, windows, gates and context), without the five searches every company gets today. Today's mapping: processors → Processors (Accelerators) and Processors (CPUs); racks → Racks and Servers; electrical → Electrical Equipment and Data Center Buildout; runtime → Models and Inference and Runtime; the rest one-to-one.
- After: the agreed searches above, under the agreed rules, with the agreed context regex and gate patterns, window 250.
- Filings: each company's latest annual filing and, for US filers, latest 10-Q, fetched with `fetch_texts()` in `watchlist_filings.py`, unchanged. TSM, MU, AMD and KVYO are cached in the scratchpad (`airole/txt/`); DELL, TER, EME, DOCN and GOOG are new fetches. TSM files a 20-F only.
- Method: as in the earlier tests. Import `watchlist_filings.py` (with `PYTHONDONTWRITEBYTECODE=1`), set its `S`, `GATED` and `CONTEXT` in memory only, and call its own `passages()`. Never edit the file. Delete any `__pycache__` left in the repo.
- Output, per company:
  - words before and after, and words per search;
  - every dropped match read, reporting any that describe what the company makes or sells in AI;
  - every newly kept match read, saying whether it is useful;
  - whether the after file establishes the role, and whether it is about the size of a news file (1,100 to 2,600 words) or much larger.
- Files go in the scratchpad, `airole/finaltest/`.
- Not in this test: VRT, CLS, SANM, OKTA, CEG, NOW, COHR, TT, ETN, CRWD (covered by earlier tests), and news.

**Still being worked out**
- Whether to filter out sentences with words like fraud, attack or threat. Filtering on words like "may" does not work.
- How news is used alongside the filings.
- Whether the filing passages and news go into one file per company, or stay separate.
- Whether to add FMP revenue segments, or other FMP endpoints.
- How to handle the companies with no SEC filings:
  - About 20 are foreign companies traded over the counter, which do not file with the SEC.
  - Five on US exchanges (XOM, BIP, SKHY, CBRS, NWE) were not found by the current fetch.
- What the AI Role step outputs.

## After the AI Role (tentative outline only, not decided)
1. **Growth potential:** does the company have high growth potential? A filter, where anything uncertain stays in.
2. **Watchlist:** does the growth justify the company's valuation and financial status?
   - Undecided whether this is one judgment over all three, or a filter on growth followed by a filter on valuation and financial status.
3. **Prioritization:** which watchlist companies get deep dives first.
4. **Deep dive:** the full analysis.
