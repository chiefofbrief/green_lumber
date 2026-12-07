# AI Deep Dive

An in-depth analysis of one company's stock: whether it can deliver a return over the next one to two years through its position in AI.

## Files
- `AI Deep Dive Shared Instructions.md`: the instructions every session follows: its role, the rules, how the answers are written, and the reader script for reading files
- `Deep Dive Prompts.md`: the five session prompts, in the order they run
- `AI Data Fetch Prompt.md`: fetches the company's data by running `profile.py`, `numbers.py`, `analyst.py`, `news.py`, `management.py`, `earnings_calls.py` and `sec_filings.py`, then combines their reports into `{TICKER}_data_summary.md`
- `AI Data Extraction Prompt.md`: builds `{TICKER}_ai_extracts.md` from the company's 10-K, 10-Q, earnings calls, news and profile, with three scripts written into the prompt: one that runs the searches and stages the passages, a reader script, and one that applies the removals
- `scripts/deep_dive_setup.py`: creates the output file, `{TICKER} AI Deep Dive {MM-DD-YY}.md`, with every header

## Sessions

The analysis runs as five sessions, in order. Each one writes its answers in `{TICKER} AI Deep Dive {MM-DD-YY}.md`, building on the answers before it.

### AI role

#### Context

Required:
- `AI Deep Dive Shared Instructions.md`: the instructions every session follows. Read first.
- `AI Sub-Sectors.md`: the AI sub-sectors, what each covers, where its growth is, and what could hold it back
- `{TICKER}_ai_extracts.md`: verbatim passages from the company's 10-K, 10-Q, earnings calls, news and profile, selected for what they say about AI, growth, risks, investment and funding
- `{TICKER}_data_summary.md`: the company's fetched data: profile, sales growth, key metrics, valuation and price, detailed financials, a peer comparison, analyst ratings, news, management, an earnings call index and a filings report

#### Questions

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors, and what gives it an edge there that would be hard to copy, such as low costs, scarce IP, real distribution, or a strong brand?
   - How much of the business is AI, and is AI core to its products and growth or an add-on? If not disclosed, say so.
   - What are its businesses outside AI, how large are they, and what drives their demand?

### Growth

#### Context

Required:
- `AI Deep Dive Shared Instructions.md`: the instructions every session follows. Read first.
- `{TICKER} AI Deep Dive {MM-DD-YY}.md`: the answer to question 1
- `AI Sub-Sectors.md`: the AI sub-sectors, what each covers, where its growth is, and what could hold it back
- `{TICKER}_ai_extracts.md`: verbatim passages from the company's 10-K, 10-Q, earnings calls, news and profile, selected for what they say about AI, growth, risks, investment and funding
- `{TICKER}_data_summary.md`: the company's fetched data: profile, sales growth, key metrics, valuation and price, detailed financials, a peer comparison, analyst ratings, news, management, an earnings call index and a filings report
- `AI Scenarios.md`: a base and a pessimistic scenario for the AI buildout over the next one to two years, and how each sub-sector fares in them
  - Read only after the answers to questions 2 and 3 are written

Available, read only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly:
  - `{TICKER}_inc_a.json` and `{TICKER}_inc_q.json`: income statements
  - `{TICKER}_bal_a.json` and `{TICKER}_bal_q.json`: balance sheets
  - `{TICKER}_cf_a.json` and `{TICKER}_cf_q.json`: cash flow statements

#### Questions

2. How fast are sales growing now, and is the pace speeding up or slowing down?
   - What is the annual growth rate, and is it speeding up or slowing down?
   - What is the quarterly growth rate, and is it speeding up or slowing down? Does it agree with the annual picture?
   - Which segments are driving the growth, and how much of it is AI? Where the AI figures differ from total growth, which better reflects the AI business?
   - How much of the growth is organic, and how much comes from acquisitions or an easy comparison with a weak period?
   - Is gross margin far above its history, suggesting part of the growth comes from higher prices rather than more volume?

3. How much could the company's sales grow over the next one to two years?
   - Where is demand growing in the company's sub-sectors, according to the Upside sections of `AI Sub-Sectors.md`?
   - Do the company's products and customers sit where that demand is growing?
   - How much could that demand add to the company's sales growth, given the size of the company and the share of its sales that comes from each sub-sector?
   - What backlog, remaining performance obligations, multiyear agreements, or new capacity does the company report? How large are they relative to sales, how much will turn into sales within a year, and can customers cancel or delay them?
   - What sales growth does management project, and over what period?

4. What could hold the company's sales growth below its potential over the next one to two years?
   - Which downsides in `AI Sub-Sectors.md` apply to the company's sub-sectors, and how exposed is the company's business to each of them?
   - How would the company's sales fare in the pessimistic scenario in `AI Scenarios.md`?
   - How much of the company's sales depends on a few customers or suppliers, and is any of that demand circular, coming from customers that the company invests in or finances, or that invest in the company?
   - What challenges to the company's growth does management discuss?
   - Could the company's businesses outside AI cushion a slowdown in its AI sales? Are they in markets growing on their own, or exposed to risks of their own, such as an industrial cycle or commodity prices?

### Financial status

#### Context

Required:
- `AI Deep Dive Shared Instructions.md`: the instructions every session follows. Read first.
- `{TICKER} AI Deep Dive {MM-DD-YY}.md`: the answers to questions 1 to 4
- `AI Scenarios.md`: a base and a pessimistic scenario for the AI buildout over the next one to two years, and how each sub-sector fares in them
- `{TICKER}_ai_extracts.md`: verbatim passages from the company's 10-K, 10-Q, earnings calls, news and profile, selected for what they say about AI, growth, risks, investment and funding
- `{TICKER}_data_summary.md`: the company's fetched data: profile, sales growth, key metrics, valuation and price, detailed financials, a peer comparison, analyst ratings, news, management, an earnings call index and a filings report

Available, read only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly:
  - `{TICKER}_inc_a.json` and `{TICKER}_inc_q.json`: income statements
  - `{TICKER}_bal_a.json` and `{TICKER}_bal_q.json`: balance sheets
  - `{TICKER}_cf_a.json` and `{TICKER}_cf_q.json`: cash flow statements

#### Questions

5. What is the company investing in AI, and what is that investment bringing to the business?
   - What is the company building or buying for AI, such as new capacity, facilities, products, or acquisitions?
   - What are the company's AI investments bringing to the business so far, such as capacity coming online, new products, or sales from acquired businesses?
   - How much of the company's spending goes to AI? If the company does not break it out, say so.
   - How has the company's investment changed against its own history, including capital spending (as a share of sales and compared with depreciation) and research and development?

6. How healthy are the company's margins, and what is AI doing to them?
   - What are the company's gross margin and operating margin, and are they high or low for the kind of business it is?
   - How have the company's gross margin and operating margin changed over the last several years, and are they widening or narrowing?
   - Where is the company's gross margin relative to its five-year low? If it is far above, what is driving the gap, and is it likely to last?
   - Is the cost of AI squeezing the company's margins, whether from serving AI (such as inference) or from its AI investments (such as depreciation on new capacity and research and development)?

7. Can the company fund its growth and its AI investment from its own cash, and keep doing so in a downturn?
   - How much cash does the company's business generate, measured as operating cash flow, free cash flow, and free cash flow after stock-based compensation?
   - How dependable is that cash: has free cash flow been consistent over the last five years, and does today's cash flow rest on margins far above history or on customer prepayments?
   - How is the company paying for its AI investment: from its own cash, or with debt or new shares, and how has that changed its debt and share count?
   - Is the company's AI investment earning a return yet, or is the company burning cash?
   - In a downturn such as the pessimistic scenario in `AI Scenarios.md`, could the company carry its debt and keep investing?

### Valuation

#### Context

Required:
- `AI Deep Dive Shared Instructions.md`: the instructions every session follows. Read first.
- `{TICKER} AI Deep Dive {MM-DD-YY}.md`: the answers to questions 1 to 7
- `{TICKER}_data_summary.md`: the company's fetched data: profile, sales growth, key metrics, valuation and price, detailed financials, a peer comparison, analyst ratings, news, management, an earnings call index and a filings report

Available, read only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly:
  - `{TICKER}_inc_a.json` and `{TICKER}_inc_q.json`: income statements
  - `{TICKER}_bal_a.json` and `{TICKER}_bal_q.json`: balance sheets
  - `{TICKER}_cf_a.json` and `{TICKER}_cf_q.json`: cash flow statements

#### Questions

8. Where do the company's valuation and stock price stand now?
   - What is the company's EV/sales, and, where its earnings are meaningful, its P/E?
   - Are those multiples high or low for the kind of business the company is?
   - How far has the stock price moved over the past 24 months, and how far is it from its 52-week high?
   - How does that price move compare with the growth in the company's sales over the same period?
   - What does the news say is behind the price move, and what do analyst ratings say about the company?

9. Is the stock price running ahead of or behind the company's growth?
   - How much of the company's potential growth is already showing in its sales, and how much is still ahead?
   - Do the company's multiples fit the growth still ahead, or do they leave little room if growth falls short?
   - If the company's margins are far above its own history, what would its multiples be if margins fell back to normal?
   - Does the stock's price move reflect a change in mood or a real change in the business?

### Wrap-up

#### Context

Required:
- `AI Deep Dive Shared Instructions.md`: the instructions every session follows. Read first.
- `{TICKER} AI Deep Dive {MM-DD-YY}.md`: the answers to questions 1 to 9
- `{TICKER}_earnings_{QUARTER}.md`, for each of the two most recent quarters: the full earnings call transcripts, with management's prepared remarks and the analysts' questions and answers

Available, read only when a figure needs verifying or the required context is incomplete:
- `{TICKER}_ai_extracts.md`: verbatim passages from the company's 10-K, 10-Q, earnings calls, news and profile, selected for what they say about AI, growth, risks, investment and funding
- `{TICKER}_data_summary.md`: the company's fetched data: profile, sales growth, key metrics, valuation and price, detailed financials, a peer comparison, analyst ratings, news, management, an earnings call index and a filings report
- The full financial statements, annual and quarterly:
  - `{TICKER}_inc_a.json` and `{TICKER}_inc_q.json`: income statements
  - `{TICKER}_bal_a.json` and `{TICKER}_bal_q.json`: balance sheets
  - `{TICKER}_cf_a.json` and `{TICKER}_cf_q.json`: cash flow statements

#### Questions

10. How credible is management's account of the company's AI opportunity?
    - How transparent is management about AI: does it give figures and specifics, and answer analysts' questions directly, or speak in general terms and deflect?
    - Has management's account of the AI opportunity stayed consistent between the two most recent earnings calls, or have its guidance, emphasis, or confidence shifted?
    - Do management's statements about AI match the company's actions, in what the company is spending on AI and what that spending is returning?

11. How big is the gap between what the price already pays for and the company's growth and financial strength?
    - What sales growth and margins does the current price imply over the next one to two years?
    - What sales growth and margins does the analysis support, given the company's potential growth, the risks to that growth, and its ability to fund the growth from its own cash?
    - How big is the gap between what the price implies and what the analysis supports (none, small, moderate, or large), and is the price ahead of or behind the company?
    - How confident is that read, given how solid the evidence behind it is?

12. How does the market's view of the company compare with this analysis?
    - What are analysts most concerned about on the earnings calls?
    - What are analysts most excited about on the earnings calls?
    - Do those concerns and hopes match the risks and growth this analysis found, or do analysts see something this analysis missed, or miss something it found?

13. How certain is this analysis, and what would make it clearer?
    - What are the key facts and assumptions this analysis rests on?
    - How certain is each key fact and assumption, given the evidence behind it?
    - Which key facts and assumptions are still unclear, and which of those unclear items could a targeted search of the company's filings and transcripts, or a web search, resolve now, and how: which file or terms to search, or which document to find?
    - Beyond the regular earnings releases, what specific future figure, disclosure, or event would clarify the unclear items that research cannot resolve now, or move the price toward the company's growth?

## Output

The analysis is one file, `{TICKER} AI Deep Dive {MM-DD-YY}.md`, saved in `analysis/stock analysis/`, where `{MM-DD-YY}` is the date the deep dive starts.

`deep_dive_setup.py` creates it before the first session runs, with a Summary header followed by a header for each of the 13 questions. Each session writes its answers under its questions' headers, and the wrap-up session writes the Summary last.

## Data sources

The company's data is in `data/companies/{TICKER}/`. Two prompts build it: `AI Data Fetch Prompt.md`, then `AI Data Extraction Prompt.md`.

### Fetched data

`AI Data Fetch Prompt.md` suggests one peer from the companies listed in the profile, and the user approves it. It then runs the other six scripts and checks that each report is complete, stopping if one is missing or incomplete. It combines the seven reports, each in full, into `{TICKER}_data_summary.md`; the transcripts and filing texts are not in it. The financial data, prices, ratings, executives and part of the news come from Financial Modeling Prep (FMP).

- `profile.py`: FMP `/profile` and `/stock-peers`. Writes `{TICKER}_profile.md`: exchange, sector, industry, country, whether the stock is an ADR, market cap, currency, employees, CEO, IPO date and years public, a description of the business, and suggested peers.
- `numbers.py`: FMP `income-statement`, `balance-sheet-statement`, `cash-flow-statement`, `revenue-product-segmentation`, `earnings`, `quote` and `historical-price-eod/dividend-adjusted`, for the company and the peer. Writes `{TICKER}_numbers.md`:
  - sales over the last four quarters, and annual and quarterly sales growth with whether it is speeding up or slowing down
  - sales by segment for the last two fiscal years
  - key metrics: gross margin and free cash flow to sales against their five-year lows, return on invested capital, and debt to sales
  - valuation: EV/sales, GAAP and adjusted P/E, the monthly closing price over 24 months against its 24-month low, and the 52-week high
  - detailed financials, as core figures and computed figures: the last five fiscal years, with the change each year, the last four quarters combined, the five-year average, growth rate and variability; and the last four quarters, with the change each quarter
  - a peer comparison table and the peer's detailed financials

  It also saves everything it fetched as JSON in `raw/`, including the full statements, for the company (`{TICKER}_inc_a.json`, `_inc_q`, `_bal_a`, `_bal_q`, `_cf_a`, `_cf_q`) and for the peer (the same names under the peer's ticker). The statements cover ten fiscal years, the last 20 quarters of the income statement, and the last 8 quarters of the balance sheet and cash flow.
- `analyst.py`: FMP `/grades-consensus` and `/grades`. Writes `{TICKER}_analyst.md`: how many analysts rate the stock Strong Buy, Buy, Hold, Sell or Strong Sell, the share rating it Sell, the consensus, and the upgrades, downgrades and initiations of the last 90 days.
- `news.py`: Perigon `/v1/stories/all` and FMP `/news/stock`. Writes `{TICKER}_news.md`: news about the company over the last three months, fetched in 30-day windows so that each month is covered. Perigon stories come with a summary and key points; FMP articles come with their text.
- `management.py`: FMP `/key-executives` and `/insider-trading/search`. Writes `{TICKER}_management.md`: the IPO date and years public, the executives with their titles and pay, and insiders' open-market purchases and sales over the last six months.
- `earnings_calls.py`: Alpha Vantage `OVERVIEW`, `EARNINGS` and `EARNINGS_CALL_TRANSCRIPT`. Writes:
  - `{TICKER}_earnings_{QUARTER}.md`: the transcripts of the two most recent earnings calls, split into prepared remarks and Q&A, with every speaker labeled
  - `{TICKER}_earnings_report.md`: each call's quarter and report date, and how many analyst questions it had
- `sec_filings.py`: SEC EDGAR `submissions/CIK{cik}.json` and the filing documents in `Archives/edgar/data/`. Writes:
  - the full text of the latest annual filing: `{TICKER}_10k.txt`, or `_20f.txt` or `_40f.txt` for a foreign company
  - for a US company, the full text of the latest 10-Q: `{TICKER}_10q.txt`
  - `{TICKER}_filings_report.md`: the filings fetched, and the 8-Ks or 6-Ks of the last six months, with the significant ones flagged

### AI extracts

`AI Data Extraction Prompt.md` builds `{TICKER}_ai_extracts.md`, a file of passages copied word for word from the company's fetched files: the annual filing and 10-Q, the earnings call transcripts, the news, the profile, the analyst ratings, the management report, the earnings call index and the filings report. It does not search `{TICKER}_numbers.md` or the data summary.

A script runs 23 searches over those files and collects every match with the text around it. The searches cover:
- the business and its segments
- AI exposure, revenue and customers
- physical infrastructure: chips, memory, foundry and packaging, networking, CPUs, cooling, power, and data center buildout
- digital infrastructure: models and inference, agents, trust and security, protocols, and data and proprietary IP
- physical AI
- shortages, pricing and backlog
- AI investments and how they are funded
- management's commentary on AI
- AI's effect on the financials
- growth drivers and outlook
- headwinds

The model then reads every passage and removes those that don't help explain how the company is involved in AI, what drives its growth, what holds it back, or how it invests and pays for it. It also removes exact duplicates. Each passage keeps a tag that names its source file, the searches that found it and the terms that matched.

## Running a deep dive

### How the sessions work together

A deep dive uses one main session and a new session for each other step: the data fetch, the AI extraction, and the five analysis sessions.

The main session is the session the user points at this README, with a ticker. It does only three things itself:
- It checks whether the company's data already exists.
- It runs `deep_dive_setup.py`.
- It checks each other session's work.

It does not run the fetch, the extraction or the analysis.

Each other step goes like this:
1. The main session gives the user a short prompt for the step.
2. The user pastes the short prompt into a new session and runs it.
3. That session pushes its work to the main branch.
4. The user goes back to the main session and says the step is done.
5. The main session pulls the main branch and checks that the work is there. If it is, the main session gives the short prompt for the next step. If it is not, the main session tells the user what is missing and does not give the next prompt.

### Short prompts

A short prompt tells the new session which prompt to run, for which ticker, and any file names that prompt needs. These are the short prompts, with AVGO as the ticker:

- Fetch:
  > Run `AI Deep Dive/AI Data Fetch Prompt.md` for AVGO.
- Extraction:
  > Run `AI Deep Dive/AI Data Extraction Prompt.md` for AVGO.
- AI role, Growth, Financial status and Valuation. Replace Growth with the session's name: AI role, Financial status or Valuation.
  > Run the Growth prompt in `AI Deep Dive/Deep Dive Prompts.md` for AVGO. Output file: `analysis/stock analysis/AVGO AI Deep Dive 12-07-26.md`.
- Wrap-up:
  > Run the Wrap-up prompt in `AI Deep Dive/Deep Dive Prompts.md` for AVGO. Output file: `analysis/stock analysis/AVGO AI Deep Dive 12-07-26.md`. Transcripts: `data/companies/AVGO/AVGO_earnings_2026Q3.md` and `data/companies/AVGO/AVGO_earnings_2026Q2.md`.

The output file is the file `deep_dive_setup.py` created in Step 4.

The wrap-up session reads the transcripts of the company's two most recent earnings calls. Their file names contain the quarter, so the wrap-up prompt has two blanks for them, `{TRANSCRIPT_1}` and `{TRANSCRIPT_2}`. The main session fills the blanks by writing the two file names into the wrap-up's short prompt. To get the names, it reads the two quarters listed in `{TICKER}_earnings_report.md`, and the file for each quarter is `{TICKER}_earnings_{QUARTER}.md`.

### Step 1: Check the data (main session)

Look in `data/companies/{TICKER}/`.
- If the folder has no `{TICKER}_data_summary.md`, go to Step 2.
- If it has one, tell the user when the data was fetched, which is the Generated date in `{TICKER}_data_summary.md`, and the latest quarter it covers, which is the first quarter listed in `{TICKER}_earnings_report.md`. Ask the user whether to reuse the data or fetch it again. To fetch it again, go to Step 2. To reuse it, go to Step 3 if `{TICKER}_ai_extracts.md` is missing, and to Step 4 if it exists.

### Step 2: Fetch the data (new session)

Give the user the fetch short prompt. In that session, the user approves a peer. When the user says it is done, check that `{TICKER}_data_summary.md` is on the main branch.

### Step 3: Extract the AI passages (new session)

Give the user the extraction short prompt. Always run this step after Step 2. When the user says it is done, check that `{TICKER}_ai_extracts.md` is on the main branch.

### Step 4: Create the output file (main session)

Run `deep_dive_setup.py` with the ticker. It creates the output file with a Summary header and a header for each of the 13 questions, and prints the file's name. Commit the file and push it to the main branch.

### Step 5: Run the analysis (five new sessions)

The five session prompts are in `Deep Dive Prompts.md`. Give the user their short prompts one at a time, in this order: AI role, Growth, Financial status, Valuation, Wrap-up. After each session, check that its answers are on the main branch, under its questions' headers in the output file. After the wrap-up, also check that the Summary is written.

The deep dive is done when the wrap-up session has pushed its answers and the Summary.
