# Watchlist Discovery — Working Notes

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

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

## Step 4: AI Role (built: see `README.md`)
Still open:
- What the AI Role step outputs.
- Reading each company's sub-sectors from Step 3's candidates file. For now they are typed in the command.

## After the AI Role (tentative outline only, not decided)
1. **Growth potential:** does the company have high growth potential? A filter, where anything uncertain stays in.
2. **Watchlist:** does the growth justify the company's valuation and financial status?
   - Undecided whether this is one judgment over all three, or a filter on growth followed by a filter on valuation and financial status.
3. **Prioritization:** which watchlist companies get deep dives first.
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
