# Watchlist Discovery — Working Notes

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

## Steps 1 to 3: Descriptions, Staging, Description pass (built: see `Working README.md`)
Still open:
- A script that combines the `picks_{subsector}.md` files into one candidates file:
  - every staged company, marked kept or not kept;
  - the sub-sectors that kept it, with each reason;
  - the columns from `descriptions.csv`.
  - It checks the picks files first: the line format, every symbol in the staged file, no duplicates.
- A first test of `Description Pass Prompt.md` on one physical and one digital sub-sector, to see whether it keeps too many or too few.

## Step 4: AI Role (built: see `Working README.md`)
Still open:
- What the AI Role step outputs.
- Reading each company's sub-sectors from Step 3's candidates file. For now they are typed in the command.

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
