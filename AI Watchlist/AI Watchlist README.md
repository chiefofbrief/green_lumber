# AI Watchlist

A watchlist of publicly traded AI companies. The full reads for each company are in `Full Profiles.md`.

## Files
- `Watchlist.md`: the deep dive priorities, then the summary table
- `Full Profiles.md`: the full reads for each company
- `Refresh Prompts.md`: the prompts that write the reads
- `AI Watchlist Shared Instructions.md`: the rules for every read in `Refresh Prompts.md`, including the reader script for reading files. It does not apply to `Prioritization Prompt.md`, which is self-contained and has its own rules and reader script.
- `Prioritization Prompt.md`: the prompt that sets the deep dive priorities
- `scripts/`: `watchlist_refresh.py`, which runs a refresh; `watchlist_numbers.py`, `watchlist_news.py` and `watchlist_filings.py`, which fetch the data; and `update_watchlist_tracking.py`, which updates the tracking columns
- `scratch/`: working files during a refresh, committed between steps and cleared by the merge
- `archive/`: earlier versions of `Full Profiles.md` and `Watchlist.md`, and earlier prompts, kept for reference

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
Can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?
- Raw data
  - OCF margin and FCF margin (figures)
  - Capex as % of sales (figures)
  - CapEx / D&A (figures)
  - SBC as % of sales (figures)
  - FCF margin for each of the last five fiscal years (figures)
  - Share count change (figures)
  - Debt / OCF (figures)
  - Net debt or net cash (figures)
  - Cash runway (figures)
  - Gross margin vs 5-year low (figures)
  - Filing passages (filings)
  - The full financial statements, including acquisitions and deferred revenue (figures)

## Watchlist

### Deep dive priorities
The companies worth a deep dive, in priority order. Set by running `Prioritization Prompt.md` (see Prioritization below).

### Summary table

#### Sub-sectors
The AI sub-sectors the company belongs to.
- Raw data
  - Company description (figures)
  - Filing passages (filings)
- Earlier reads
  - News AI
- Context
  - `AI Sub-Sectors.md`

#### Origin
How the company entered the watchlist in the first run. A record, not a judgment of quality.
- **Composite top 30**, **Scenario Shortlist**, **Sub-sector Shortlist top 10**
  - From the shortlists of an earlier screening pipeline
- **Manual add, from Candidate files**
  - Added by judgment from that pipeline's candidate lists
- **Manual add, outside Candidate files**
  - Added by hand, not drawn from the candidate lists

#### Last update
The date the company's reads were last written.
- Set by `watchlist_refresh.py` merge

#### Change since update
How far the price has moved since the Last update date.
- Raw data
  - The latest price from `quote`, against the close on the Last update date from `historical-price-eod/light`
- Updated by `update_watchlist_tracking.py`, and reset to +0.0% by `watchlist_refresh.py` merge

#### Next earnings
The company's next scheduled earnings report.
- Raw data
  - The earliest report date on or after the run date, from `earnings`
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
  - Gross margin vs 5-year low, the last four quarters' gross margin minus the lowest yearly gross margin of the last five years (the number of years is shown when fewer than five)
  - OCF margin, operating cash flow over sales
  - FCF margin, free cash flow over sales
  - Capex as % of sales, capital expenditure over sales
  - CapEx / D&A, capital expenditure over depreciation and amortization
  - SBC as % of sales, stock-based compensation over sales
  - FCF margin for each of the last five fiscal years
  - Share count change, basic weighted shares in the latest quarter against the same quarter a year earlier
  - Debt / OCF, total debt in the latest quarter over trailing operating cash flow
  - Net debt or net cash, total debt minus cash and short-term investments, in the company's reporting currency, with cash and short-term investments each shown
  - Cash runway, cash and short-term investments over trailing free cash outflow, in years, when free cash flow is negative
  - Also saved as data, for `watchlist_refresh.py` to build the read tables from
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
  - EV/sales, market cap plus total debt minus cash and short-term investments, divided by trailing sales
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
  - Business and segments
  - Customer concentration
  - Shortage, pricing and backlog
  - AI investments
  - Customer deposits and advance payments
- Each passage is labeled with the filing it came from and the searches that found it
- Each passage is widened to whole sentences
- Broad terms that name a company's own core business, such as "nuclear" or "DRAM", count only where AI or data centers are mentioned within two sentences, so a company's own business doesn't flood its passages

### Context files
These are reference documents the reads draw on for context, not data.
- `AI Sub-Sectors.md`
  - The AI sub-sectors, what each covers, and where its growth (Upside) and risks lie

## Refresh process

A refresh rewrites a company's reads with new data. A full refresh, after earnings, rewrites all seven reads; a valuation refresh, after a price move, rewrites News, Valuation and Overall case. It runs in three steps, all through `watchlist_refresh.py`, from the repository root with `FMP_API_KEY` set:
1. Start: record the companies and fetch their data.
2. Build and fill one table per read, in order: News, AI Role, Current growth, Potential growth, Financial status, Valuation, Overall case.
3. Merge: copy the new reads into `Full Profiles.md` and update the summary table in `Watchlist.md`.

Commit after each step. The steps can all run in one session, or each in its own session: every step starts from the files committed by the steps before it.

Never edit `Full Profiles.md` directly.

### Updating the tracking columns
- Run `update_watchlist_tracking.py` from the repository root, with `FMP_API_KEY` set
- The only input is each company's Last update date
- It checks every company in the summary table, so it takes several minutes
- For every company in the summary table, it fetches from FMP
  - `historical-price-eod/light`, for the close on the Last update date (or the last close before it)
  - `quote`, for the latest price
  - `earnings`, for past and upcoming report dates
- It rewrites Change since update and Next earnings, and the tracking date at the top, and changes nothing else
- It then prints the companies that need new reads, and why
  - Earnings reported since the Last update date: a full refresh
  - Price moved more than 15% either way since the Last update date: a valuation refresh

Refresh only the companies you are asked to refresh. If you are given the companies, you do not need to run `update_watchlist_tracking.py`.

### Start
- Run `watchlist_refresh.py start --full SYMBOL [SYMBOL ...] --valuation SYMBOL [SYMBOL ...]`
- It writes `scratch/Refresh list.md`, listing each company and its kind of refresh
- It then fetches the data into `scratch/`
  - `watchlist_numbers.py`, for every company: `SYMBOL_numbers.md` (the figures, each with its definition), `SYMBOL_figures.json` (the same figures as data, for building the read tables) and `SYMBOL_statements.json` (the full statements)
  - `watchlist_news.py`, for every company: `SYMBOL_news.md`
  - `watchlist_filings.py`, for full-refresh companies: `SYMBOL_filings.md`
- It ends by listing any company whose data is missing

### One step per read
For each read, in order:
1. Run `watchlist_refresh.py build "READ"`, with the read's name, for example `build "Potential growth"`. It writes `scratch/READ.md`: one row per company that needs the read, holding only the inputs its prompt names, and an empty output column. For valuation-refresh companies, Potential growth and Financial status are taken from `Full Profiles.md`.
2. Read `AI Watchlist Shared Instructions.md` in full, then run that read's prompt in `Refresh Prompts.md` for every row, writing each row's output into the table as you finish it.
3. Commit.

Full-refresh companies appear in all seven tables; valuation-refresh companies appear only in the News, Valuation and Overall case tables.

### Intermediate reads
Reads that other reads were built on. They are kept only in their tables in `scratch/` during a refresh, not in either final file.
- **News AI**
  - What the news says the company is doing in AI
  - Built from the news articles
- **News Sentiment**
  - What tone the coverage takes, and why
  - Built from the news articles
- **Current growth**
  - How fast sales are growing now, and whether growth is speeding up or slowing down
  - Built from the four growth figures, the gross margin vs 5-year low, revenue by segment, and the full financial statements when a figure needs explaining (figures)

### Merge
- Run `watchlist_refresh.py merge`
- It stops without changing anything if any output in the tables is empty
- It replaces each company's reads in `Full Profiles.md`: AI Role, Overall case, Potential growth, Valuation and Financial status for a full refresh; Valuation and Overall case for a valuation refresh
- In the summary table in `Watchlist.md`, it updates Sub-sectors (full refresh only), sets Last update to that date and resets Change since update to +0.0%
- It deletes the files in `scratch/`
- Commit

## Prioritization

- Run it whenever you want the deep dive priorities redone
- Point a session at `Prioritization Prompt.md`. It goes through every company in `Full Profiles.md` in batches of 10, lists the companies worth a deep dive after each batch, then suggests a priority list of up to 10 and asks for your thoughts
- The agreed list goes in the Deep dive priorities section of `Watchlist.md`
- The prompt is self-contained: `AI Watchlist Shared Instructions.md` does not apply to it.

## Finding new companies

Not yet designed. The current list came from a discovery pipeline built on the screener:
- `AI Sub-Sector Shortlist Prompt (Shortlist 1).md` picked the companies in each sub-sector from the screener, producing the candidate files and the sub-sector shortlists. A rerun of discovery would start here.
- `AI Sub-Sector Scenario Shortlist Prompt (Shortlist 2).md` and `AI Composite Shortlist Prompt (Shortlist 3).md` produced the scenario and composite shortlists.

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
