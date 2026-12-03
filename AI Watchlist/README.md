# AI Watchlist

A watchlist of publicly traded AI companies. The full reads for each company are in `Full Profiles.md`.

## Files
- `Watchlist.md`: the deep dive priorities, then the summary table
- `Full Profiles.md`: the full reads for each company
- `Refresh Prompts.md`: the prompts that write the reads
- `scripts/`: `watchlist_numbers.py`, `watchlist_news.py` and `watchlist_filings.py`, which fetch the data, and `update_watchlist_tracking.py`, which updates the tracking columns
- `scratch/`: working files during a refresh, not kept in git
- `archive/`: earlier versions of `Full Profiles.md` and `Watchlist.md`, kept for reference

## Outputs
- **Full profiles** (`Full Profiles.md`): the reads for each company, described under Full profiles below
- **Watchlist** (`Watchlist.md`): the deep dive priorities, then the summary table, described under Watchlist below

## Full profiles

### AI Role
What the company does in AI, its products and customers, and how much of the business it is
- Raw data
  - The company description (figures)
  - Revenue by segment (figures)
  - Filing passages (filings)
- Earlier reads
  - News AI
- Context
  - `AI Sub-Sectors.md`

### Overall case
Is this company worth prioritizing as a candidate for a deep dive, and why? It gives the case for, the case against, and what the case hinges on, without deciding.
- Earlier reads
  - Potential growth
  - Valuation
  - Financial status

### Potential growth
What growth is expected over the next 1-2 years, and how much of it is still ahead rather than already visible?
- Raw data
  - Trailing sales and market cap (figures)
  - Filing passages (filings)
- Earlier reads
  - Sub-sectors
  - AI Role
  - Current growth
- Context
  - The Upside section of each of the company's sub-sectors in `AI Sub-Sectors.md`

### Valuation
How much of the expected growth is already in the price?
- Raw data
  - EV/sales and P/E (figures)
  - 1-year price change and distance from the 52-week high (figures)
  - Gross margin vs 5-year low (figures)
  - The full financial statements, when a figure needs explaining (figures)
- Earlier reads
  - News Sentiment
  - Potential growth

### Financial status
Can the company sustain its growth from the cash its business generates, in good times and in a downturn?
- Raw data
  - OCF margin and FCF margin (figures)
  - Capex as % of sales (figures)
  - SBC as % of sales (figures)
  - FCF margin for each of the last five fiscal years (figures)
  - Share count change (figures)
  - Debt / OCF (figures)
  - Net debt or net cash (figures)
  - Gross margin vs 5-year low (figures)
  - Filing passages (filings)
  - The full financial statements, including acquisitions and deferred revenue (figures)

## Watchlist

### Deep dive priorities
Current holdings are ordered by how likely a deep dive is to end in trimming or selling, to free up cash. New positions are ordered by the gap between the company's growth and financial strength and what the price already pays for, whether that gap is already visible or depends on something a deep dive can verify.

### Summary table

#### Sub-sectors
The AI sub-sectors the company belongs to.
- Raw data
  - Company description (figures)
- Earlier reads
  - News AI
- Context
  - `AI Sub-Sectors.md`

#### Origin
How the company entered the watchlist, before tiering. A record, not a judgment of quality.
- **Composite top 30**, **Scenario Shortlist**, **Sub-sector Shortlist top 10**
  - From the shortlists of an earlier screening pipeline
- **Manual add, from Candidate files**
  - Added by judgment from that pipeline's candidate lists
- **Manual add, outside Candidate files**
  - Added by hand, not drawn from the candidate lists

#### Last update
The date the company's reads were last written.
- Set by whoever reruns the reads

#### Change since update
How far the price has moved since the Last update date.
- Raw data
  - The latest price from `quote`, against the close on the Last update date from `historical-price-eod/light`
- Updated by `update_watchlist_tracking.py`

#### Next earnings
The company's next scheduled earnings report.
- Raw data
  - The earliest report date on or after the update date, from `earnings`
- Updated by `update_watchlist_tracking.py`

## Data sources

All raw data comes from the Financial Modeling Prep (FMP) API, except the filings, which come from SEC EDGAR. Each endpoint is called as `https://financialmodelingprep.com/stable/` plus the endpoint name, with `?symbol=TICKER` and any period or limit shown, for example `https://financialmodelingprep.com/stable/income-statement?symbol=AAPL&period=quarter&limit=12`.

### Figures
Fetched by `watchlist_numbers.py`, using the fetch in the stock script `numbers.py`.
- `income-statement`, `balance-sheet-statement` and `cash-flow-statement`, annual (last 10 years) and quarterly (last 20 quarters for the income statement, last 8 for the others)
  - Saved in full, so a figure that needs explaining can be checked against the statements
- Calculated from them, over the last four quarters (the last two half-years for companies that report half-yearly)
  - Trailing sales, gross profit and net income (last four quarters)
  - Sales growth over the trailing twelve months, the last four quarters against the four before
  - Sales growth in the latest quarter, against the same quarter a year earlier
  - Trailing growth acceleration, this year's trailing growth minus last year's
  - Quarterly growth acceleration, the latest quarter's year-on-year growth minus the same figure four quarters earlier
  - Gross margin vs 5-year low, the last four quarters' gross margin minus the lowest yearly gross margin of the last five years
  - OCF margin, operating cash flow over sales
  - FCF margin, free cash flow over sales
  - Capex as % of sales, capital expenditure over sales
  - SBC as % of sales, stock-based compensation over sales
  - FCF margin for each of the last five fiscal years
  - Share count change, basic weighted shares in the latest quarter against the same quarter a year earlier
  - Debt / OCF, total debt in the latest quarter over trailing operating cash flow
  - Net debt or net cash, total debt minus cash and short-term investments, in the company's reporting currency
- `revenue-product-segmentation`
  - Revenue by segment, for the latest fiscal year and the year before
- `profile`
  - The company description
- `quote`
  - Price, market cap and 52-week high
- `stock-price-change`
  - 1-year price change
- `quote-short`
  - Exchange rates, to convert sales, net income, debt and cash to USD
- Calculated from the above, in USD
  - EV/sales, market cap plus total debt minus cash, divided by trailing sales
  - P/E, market cap divided by trailing net income
  - Distance from the 52-week high

### News
Fetched by `watchlist_news.py`, using the FMP fetch in the stock script `news.py`.
- `news/stock`
  - Articles by symbol, in three 30-day windows covering three months

### Filings
Fetched by `watchlist_filings.py`, using the EDGAR fetch in the stock script `sec_filings.py`.
- The latest annual filing (10-K, or 20-F or 40-F for foreign filers) and, for US filers, the latest 10-Q
- Searched for passages on
  - The company's own sub-sectors
  - Customer concentration
  - Shortage, pricing and backlog
  - AI investments
- Each passage is labeled with the filing it came from and the searches that found it

### Context files
These are reference documents the reads drew on for context, not data.
- `AI Sub-Sectors.md`
  - The AI sub-sectors, what each covers, and where its growth (Upside) and risks lie

## Refresh process

A refresh rewrites a company's reads with new data. It runs in four stages:
1. Run `update_watchlist_tracking.py` to identify the companies that need a refresh, and which kind.
2. Fetch their data with `watchlist_numbers.py`, `watchlist_news.py` and `watchlist_filings.py`.
3. For each company in turn, run the prompts in `Refresh Prompts.md` for its kind of refresh.
4. Copy the new reads into `Full Profiles.md`, and update the summary table in `Watchlist.md`.

### Updating the tracking columns
- Run `python3 "AI Watchlist/scripts/update_watchlist_tracking.py"` from the repository root, with `FMP_API_KEY` set
- The only input is each company's Last update date
- For every company in the summary table, it fetches from FMP
  - `historical-price-eod/light`, for the close on the Last update date (or the last close before it)
  - `quote`, for the latest price
  - `earnings`, for past and upcoming report dates
- It rewrites Change since update and Next earnings, and the tracking date at the top, and changes nothing else
- It then prints the companies that need new reads, and why
  - Earnings reported since the Last update date: a full refresh
  - Price moved more than 15% either way since the Last update date: a valuation refresh

### Full refresh, after earnings
1. Fetch the data for the companies to refresh:
   - `python3 "AI Watchlist/scripts/watchlist_numbers.py" SYMBOL [SYMBOL ...]`
   - `python3 "AI Watchlist/scripts/watchlist_news.py" SYMBOL [SYMBOL ...]`
   - `python3 "AI Watchlist/scripts/watchlist_filings.py" SYMBOL [SYMBOL ...]`
2. For each company in turn, run all seven prompts in `Refresh Prompts.md`, in order: News, AI Role, Current growth, Potential growth, Financial status, Valuation, Overall case. Finish one company before starting the next.
3. Finish the refresh (below).

### Valuation refresh, after a price move
1. Fetch the data for the companies to refresh:
   - `python3 "AI Watchlist/scripts/watchlist_numbers.py" SYMBOL [SYMBOL ...]`
   - `python3 "AI Watchlist/scripts/watchlist_news.py" SYMBOL [SYMBOL ...]`
2. For each company in turn, copy its current Potential growth read from `Full Profiles.md` into its scratch file, then run three prompts in `Refresh Prompts.md`, in order: News, Valuation, Overall case.
3. Finish the refresh (below).

### Intermediate reads
Reads that other reads were built on. They are not in either final file.
- **News AI**
  - What the news says the company is doing in AI
  - Built from the news articles
- **News Sentiment**
  - What tone the coverage takes, and why
  - Built from the news articles
- **Current growth**
  - How fast sales are growing now, and whether growth is speeding up or slowing down
  - Built from the four growth figures, the gross margin vs 5-year low and revenue by segment (figures)

### Finishing a refresh
- Every read is written to the company's scratch file, `scratch/{SYMBOL}_reads.md`. Never edit `Full Profiles.md` directly.
- Once all companies are done, write a small script that replaces each refreshed company's reads in `Full Profiles.md` with the new ones from its scratch file: AI Role, Overall case, Potential growth, Valuation and Financial status for a full refresh; Valuation and Overall case for a valuation refresh.
- In the summary table in `Watchlist.md`, update each refreshed company's Sub-sectors if AI Role changed them.
- When a company's reads are rerun, set its Last update to that date
- Delete the files in `scratch/`.

## Archived fields (first run, November 2026)

These fields, context files and sources belong to the first run. They appear only in the files in `archive/`, are kept for reference, and are not part of the refresh.

### Downturn exposure (in `archive/Full Profiles 2026-11.md`)
If the pessimistic scenario comes to pass, how much of the company's demand and earnings is at risk, and what cushions it?
- Raw data
  - Gross margin vs 5-year low (screener)
- Earlier reads
  - Sub-sectors
  - AI Role
  - Current growth
- Context
  - The pessimistic scenario in `AI Scenarios.md`

### Tier (in `archive/Watchlist 2026-11.md`)
Which companies to prioritize.
- **Strong**
  - Meaningful growth still ahead that the price does not already fully believe in, with nothing seriously undercutting it
- **Borderline**
  - Close to strong, held back by one problem
- **Mixed**
  - A real case for growth, with at least one real problem
- **Thin**
  - Little growth ahead, or problems that outweigh the case
- There is no cap on the number of companies in any tier
- Earlier reads
  - Overall case
  - Potential growth, Valuation, Financial status and Downturn exposure, where they helped

### Tier reason (in `archive/Watchlist 2026-11.md`)
Why the company is in its tier, naming both sides.
- Earlier reads
  - The same as Tier

### Context file
- `AI Scenarios.md`
  - A base and a pessimistic scenario for the AI buildout, with how each sub-sector fares in them

### Sources used in the first run
#### Screener
Built by the screener script `large_actives_with_metrics.py`.
- `company-screener`
  - The universe of companies, with market cap and industry
- `profile`
  - The company description
- `income-statement`, quarterly, last 12 quarters
  - Trailing sales, gross profit and net income (last four quarters)
  - Sales growth over the trailing twelve months, the last four quarters against the four before
  - Sales growth in the latest quarter, against the same quarter a year earlier
  - Trailing growth acceleration, this year's trailing growth minus last year's
  - Quarterly growth acceleration, the latest quarter's year-on-year growth minus the same figure four quarters earlier
- `income-statement`, annual
  - Gross margin vs 5-year low, the last four quarters' gross margin minus the lowest yearly gross margin of the last five years
- `balance-sheet-statement`, quarterly
  - Total debt and cash, from the latest quarter
- Calculated from the above, in USD
  - EV/sales, market cap plus total debt minus cash, divided by trailing sales
  - P/E, market cap divided by trailing net income

#### Prices
Fetched at a set closing date.
- `quote`
  - Price, market cap and 52-week high
- `stock-price-change`
  - 1-year price change
- Calculated from the above
  - EV/sales and P/E recomputed at that price, using the screener's sales, net income, debt and cash
  - Distance from the 52-week high

## Finding new companies

Not yet designed. The current list came from a discovery pipeline built on the screener:
- `prompts/AI Sub-Sector Shortlist Prompt (Shortlist 1).md` picked the companies in each sub-sector from the screener, producing the candidate files and the sub-sector shortlists. A rerun of discovery would start here.
- `prompts/AI Sub-Sector Scenario Shortlist Prompt (Shortlist 2).md` and `prompts/AI Composite Shortlist Prompt (Shortlist 3).md` produced the scenario and composite shortlists.
