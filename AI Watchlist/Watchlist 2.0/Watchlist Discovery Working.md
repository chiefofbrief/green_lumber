# Watchlist Discovery — Working Notes

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

## Steps 1 to 3: Descriptions, Staging, Description pass, Combine candidates (built: see `Working README.md`)

## Step 4: AI Role (built: see `Working README.md`)
Objective (agreed): narrow the candidates to the companies with a credible path to meaningfully benefit from the growth of their sub-sectors, and give the growth step the context it needs to judge them.
Steps (agreed):
1. Gather (script): for each company in `candidates.csv`, its filing passages, revenue breakdown and news in one source file.
2. AI Role read (prompt, in batches): each session reads all of `AI Sub-Sectors.md` as context, then writes each company's AI Role read from its description and source file. No keep or drop, no sub-sector labels, and no earlier labels or reasons.
3. Collect (script): joins the reads for the judge.
4. Judge (prompt): decides each company's sub-sectors (added or dropped) and whether it has a credible path to meaningfully benefit. Its file, with reasons, is saved.
5. Combine (script): one file for the growth step: each kept company, its sub-sectors and its AI Role read. No judge reasons.

Decided:
- AI Role read objective: give an accurate, evidence-based account of each company's business: what it does today across the AI sub-sectors, and what it is positioned to do, so the judge and the growth step can decide without reading the sources.
- AI Role read question: what does the company do today, and what is it well positioned to do, across the AI sub-sectors? Fact and inference are kept visibly separate.
- AI Role read criteria (agreed):
  1. Fact and inference stay separate. "Today" reports what the sources show, naming each source (10-K, 10-Q, revenue figures, news, or "(background knowledge)"). "Well positioned" ties every point to that evidence.
  2. "Today" covers the whole business: what it sells and to whom; how large each part is and how fast it is growing, where the figures show it; what is outside the AI sub-sectors and how large; management's stated plans and guidance, with their periods; what it is investing in.
  3. When the sources show nothing, say so plainly. One source saying nothing is silence; nothing in any source is absence. Thin news is missing information, especially for smaller companies.
  4. "Well positioned" rests on what the company offers, its capabilities and its plans, not on how often it mentions AI.
  5. Weight by size: something small gets a brief mention.
  6. No judgments: no keep or drop, no verdict on a credible path, no assessment of growth.
  - The read may name sub-sectors where the evidence ties the company to them.
- AI Role read output (agreed): two sections, "What it does today" (one to three paragraphs) and "What it is well positioned to do in AI" (one paragraph, always present, shorter when Today already shows the position), under a heading with the symbol and name. One file per company, `ai_role_reads/{SYMBOL}_ai_role_read.md`, collected into `ai_role_reads.md`.
- Each step gets source material, not the previous step's conclusions. Conclusions are saved for training.
- Physical filing searches stay tied to each company's sub-sectors; any digital sub-sector runs all digital searches.
- Step 1 is built and tested: `ai_role_gather.py --candidates [sub-sectors]`, about 11 seconds a company. Filings older than two years count as none.

Still open:
- Step 2: `AI Role Read Prompt.md` is written, not yet tested. Batches of 20, marked done in `ai_role_batches.md`.
- Step 4: one run per sub-sector, or batches by industry with all of `AI Sub-Sectors.md` in every session.
- The question and criteria drafted for the judge, and the output of each step.
- After the first full run: reorganize `output/` so main outputs sit at the top and each step's working files sit in its own subfolder, and list every file in the README.

## After the AI Role (agreed, not built)
1. **Growth:** one read covering growth now and ahead, with a filter. The bar is strict: strong growth ahead, driven by AI. Run Steps 1 to 4, check the count, and tighten the bar if the list is over about 100.
2. **Watchlist:** the companies that pass growth. Price and financials do not decide entry.
3. **Prioritization:** does the growth justify the financials and the price right now? Sets the deep-dive order.
4. **Deep dive:** the full analysis.

## To do: deep dive search changes (agreed, not yet made)
From what this session's AI Role tests showed. The searches are in `AI Data Extraction Prompt.md`.
1. Cut the company names TSMC, Amkor and Arm-based. At TSM, "TSMC" alone pulled in 11,358 of 15,676 words.
2. DDR term: `\b(LP)?DDR\d\b` becomes `\b(LP)?DDR\dX?\b`, to catch LPDDR5X.
3. AEC term: `\bAEC\b` becomes `\bAECs?\b`, to catch the plural.
4. Trust: add "AI security" and "securing AI". They recovered CrowdStrike's core AI role.
5. Runtime: drop "model" and "software" from the agent patterns (insurance, sales and transfer agents, "business model"); cut `sandbox` and `harness.{0,40}(agent|model)`.
6. Trust: drop "model" from the governance and observability patterns ("governance model").
- Optional, untested: hybrid bonding, hard disk drives and HDDs, active electrical cables, retimers, NPUs, FPGAs, WebMCP, universal commerce protocol, model or inference routing, solar, batteries.
- Keep in the deep dive: product names, shortage, pricing, backlog, buildout and permit terms, intellectual property and AI patterns, ungated broad terms. The deep dive's questions need them, and its review step removes the excess.
- Beyond searches: the deep dive's data summary could use the filings' revenue tags (segment and product revenue with growth), and its tags could show each passage's period.

## To address once the infrastructure is built
- Applications: no sub-sector in `AI Sub-Sectors.md` covers companies whose product is an AI application (e.g., SoundHound). Decide whether to add one.
