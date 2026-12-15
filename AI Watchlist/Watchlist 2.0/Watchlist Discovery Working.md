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
- Each step gets source material, not the previous step's conclusions. Conclusions are saved for training.
- Physical filing searches stay tied to each company's sub-sectors; any digital sub-sector runs all digital searches.
- Step 1 is built and tested: `ai_role_gather.py --candidates [sub-sectors]`, about 11 seconds a company. Filings older than two years count as none.
- Step 2 is built and tested: `AI Role Read Prompt.md`. Each session costs about 100k tokens of setup plus about 10k per company.

Still open:
- Fix first: the filing searches have no generic AI terms ("artificial intelligence", "machine learning", "AI"); they appear only in the gate. Amazon's 10-K and 10-Q returned no passages.
- Fix next: `ai_role_revenue.py` repeats one figure across unrelated rows (KMI: 8,212).
- Set `BATCH_SIZE` from a measured run after the search fix, since the sources files will grow.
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
