# Descriptions Phase — Working Notes

Steps 1 to 3: from the universe of companies to the ones the model keeps from their descriptions.

## Step 1: Descriptions (built and tested: `descriptions.py`)
- The same filters as `scripts/screener scripts/large_actives_with_metrics.py` (exchanges, industry exclusion, $1B market cap, $1M daily dollar volume, $10M prior-year sales in USD), plus a 10% growth floor: trailing-year or latest-quarter sales growth of at least 10%.
- Output: `descriptions.csv` with symbol, company name, industry and description, and nothing else. Each later step fetches its own data.
- Calls: per company, the profile and the quarterly income statement, plus exchange rates.
- Accepted limitations: companies that report every six months get growth over the wrong periods, and companies with fewer than 8 quarters of history are dropped.

## Step 2: Staging (built and tested: `staging.py`)
- The 12 sub-sectors' industries, searches and paired terms, copied word for word from the staging script in `prompts/AI Sub-Sector Shortlist Prompt (Shortlist 1).md`, with the same matching logic.
- One run for all 12 sub-sectors over `descriptions.csv`.
- Outputs:
  - `staged.csv`: one row per staged company, with its columns from `descriptions.csv`, the sub-sectors it was staged in, and why for each (its industry, or the searches and terms that matched).
  - `staged_{subsector}.md`, one per sub-sector: entries grouped by industry, each a tag `[SYMBOL | Company Name | Industry | matches]` followed by the description.
- Prints the counts per sub-sector and in total.
- Added: a Chip design search in processors (electronic design automation, EDA, chip design or verification, IC design). Without it, Cadence was not staged in processors.

## Step 3: Description pass (agreed, not built)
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
  - the columns from `descriptions.csv`.
- The script checks the picks files: the line format, every symbol in the staged file, no duplicates.
- We live with whatever count comes out.
- Test: the six companies Shortlist 1 missed and that were later added by hand (KVYO, U, CDNS, SNPS, BRZE, DUOL) should be kept.

