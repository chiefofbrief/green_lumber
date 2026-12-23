# AI Watchlist 2.0

Builds the list of confirmed AI companies from every stock on US exchanges, then narrows it by growth, in three parts. All three parts are built; steps 13 to 16 are the next to run.

## Map

**Part 1: Potential AI companies.** Screens every stock on US exchanges for our minimum criteria, then has the model judge each remaining company from its description and keep those that might have a substantial role in AI. The kept companies are the potential AI companies.
1. AI market screen (script) → `ai_market_screen.csv`
2. AI sub-sector keyword match (script)
3. AI description pass (prompt, one session per sub-sector)
4. Potential AI companies (script) → `potential_ai_companies.csv`

**Part 2: Confirmed AI companies.** Gathers each potential AI company's SEC filings, revenue figures and recent AI news. The model writes an account of its AI role from those sources, then judges from that account whether the role is substantial enough to keep. The kept companies are the confirmed AI companies.

5. AI role sources (script)
6. AI role read (prompt, one session per batch)
7. AI role judge batches (script)
8. AI role judge (prompt, one session per batch)
9. Confirmed AI companies (script) → `confirmed_ai_companies.csv`

**Part 3: Growth.** Narrows the confirmed AI companies by growth. The kept companies are the high growth potential AI companies.

Current growth gathers each company's sales, margin, acquisition and financing figures, and the model writes an account of how its sales are growing now.

Potential growth gathers each company's size, investment figures and filing passages on committed demand, investments and customer concentration. From these, and from the AI role and current growth reads, the model writes an account of how much sales growth each company has ahead of it from AI. A judge then keeps the companies with high potential for sales growth from AI.

10. Growth sources (script)
11. Current growth read (prompt, one session per batch)
12. Potential growth sources (script)
13. Potential growth read (prompt, one session per batch)
14. Potential growth judge batches (script)
15. Potential growth judge (prompt, one session per batch)
16. High growth potential AI companies (script) → `high_growth_potential_ai_companies.csv`

## Running it
- Run the steps in order. Each step's How to run says when it can start.
- Run scripts from the repository root, as `python3 "AI Watchlist 2.0/{script}"`. Steps 1, 5, 10 and 12 need the `FMP_API_KEY` environment variable.
- For prompt steps, give the prompt file to the model. It also runs its commands from the repository root.
- `AI Sub-Sectors.md`, at the repository root, is read by steps 3, 6, 8 and 13.
- Everything is written to `AI Watchlist 2.0/output/`. Every script takes `--out DIR` to write somewhere else.
- **Before a full rerun, move or delete the old `output/` folder.** Some steps can't tell an old run's files from new ones.

## Output layout
- **At the top of `output/`:** the four lists.
  - `ai_market_screen.csv`
  - `potential_ai_companies.csv`
  - `confirmed_ai_companies.csv`
  - `high_growth_potential_ai_companies.csv`
- **`part1_potential_ai_companies/`**
  - `2_keyword_match/`
  - `3_description_pass/`
- **`part2_confirmed_ai_companies/`**
  - `5_ai_role_sources/` (with `parts/`)
  - `6_ai_role_read/`
  - `7_ai_role_judge_batches/`
  - `8_ai_role_judge/`
  - `9_confirmed_ai_companies/`
- **`part3_growth/`**
  - `10_growth_sources/`
  - `11_current_growth_read/`
  - `12_potential_growth_sources/`
  - `13_potential_growth_read/`
  - `14_potential_growth_judge_batches/`
  - `15_potential_growth_judge/`
  - `16_high_growth_potential_ai_companies/`

Each step's Output section lists its files.

## Part 1: Potential AI companies

Screens every stock on US exchanges for our minimum criteria, then has the model judge each remaining company from its description and keep those that might have a substantial role in AI. The kept companies are the potential AI companies.

### Step 1: AI market screen

#### What it's for
Screens every stock on US exchanges, including OTC, down to the companies that meet our minimum criteria, with each one's description for the later steps.

#### How to run
```bash
python3 "AI Watchlist 2.0/ai_market_screen.py"
```
- Needs `FMP_API_KEY`.

#### What it does
1. Pulls every actively trading stock with a market cap of at least $1B on NASDAQ, NYSE, AMEX, OTC and PNK. No ETFs or funds; ADRs and foreign shares are included.
2. Drops excluded industries (`EXCLUDED_INDUSTRIES` in the script): banks, insurance, asset management, capital markets, mortgages and diversified financials; REITs and real estate; precious metals; biotechnology. Other financials, such as credit services (Visa), stay in.
3. Drops companies under $1M of daily dollar volume (price × volume).
4. Fetches each remaining company's description and its last 12 quarterly income statements.
5. Drops companies with under $10M of sales in the year before the trailing year (the 4 quarters before the latest 4), in US dollars. That year is the base growth is measured from, so the floor keeps tiny bases from showing large growth. A company whose currency can't be converted is dropped.
6. Keeps a company if **either** growth measure is at least 10%; one is enough:
   - trailing-year growth: sales over the latest 4 quarters against the 4 quarters before;
   - latest-quarter growth: the latest quarter's sales against the same quarter a year earlier.

#### API calls (FMP)
- `company-screener`: one call per exchange.
- `profile`: one call per company, for the description.
- `income-statement` (quarterly): one call per company.
- `quote-short`: exchange rates, one call per currency.

#### Known limitations
- Companies that report every six months get growth measured over the wrong periods.
- Companies with fewer than 8 quarters of history are dropped.

#### Output
`ai_market_screen.csv`, at the top of `output/`: one row per company, with the columns `symbol`, `company_name`, `industry` and `description`.

It prints the count left after each filter.

### Step 2: AI sub-sector keyword match

#### What it's for
For each of the 12 sub-sectors, gathers every screened company that might belong to it, so the AI description pass has a manageable list to judge. It gathers only; it doesn't judge.

#### How to run
```bash
python3 "AI Watchlist 2.0/ai_keyword_match.py"
```
- Run it after step 1. It reads `ai_market_screen.csv`.

#### What it does
For each sub-sector, a company is matched if either:
1. its industry is one of the sub-sector's industries (`industries` in the script); or
2. its description matches one of the sub-sector's searches (`searches` in the script), such as "transceivers" or "data center" for networking.

Broad words that are common outside AI can be set to count only when a context word also appears in the same description (`paired` in the script). Only networking uses this today.

A company can match several sub-sectors.

#### API calls
None.

#### Known limitations
- A company outside the listed industries whose description uses none of the search terms is missed, even if it has an AI role.
- It relies on FMP's descriptions, which can be out of date or leave out businesses.

#### Output
In `output/part1_potential_ai_companies/2_keyword_match/`:
- `ai_keyword_match_{subsector}.md`: 12 files, one per sub-sector. These are what the model reads in step 3. Each company is one entry, sorted by industry, then company name: a tag `[SYMBOL | Company Name | Industry | matches]` followed by its description. A company matched by its industry alone is tagged `no match`.
- `ai_keyword_match_all.csv`: one row per matched company. Step 4 uses it to check the picks. Its columns:
  - `symbol`, `company_name`, `industry`, `description`: from `ai_market_screen.csv`;
  - `subsectors`: the sub-sectors it matched, separated by ", ";
  - `why`: why it matched each one (its industry, or the searches and terms that matched).

It prints the number matched in each sub-sector, split by industry and by search, and the total.

### Step 3: AI description pass

#### What it's for
Decides which matched companies might have a substantial role in AI, judging one sub-sector at a time from each company's description. The companies it keeps become the potential AI companies.

#### How to run
Give `AI Description Pass Prompt.md` to the model with one sub-sector name. Run one session for each of the 12 names: `networking`, `power`, `electrical`, `wafers`, `cooling`, `data`, `trust`, `runtime`, `processors`, `racks`, `memory`, `tools`. These are the sub-sectors in `AI Sub-Sectors.md`, and step 2 made one list for each.
- Run the sessions after step 2. They can run in parallel, since each reads and writes only its own sub-sector's files.

#### What it does
1. Reads the sub-sector's section of `AI Sub-Sectors.md`.
2. Reads that sub-sector's keyword-match list, `ai_keyword_match_{subsector}.md`, in full.
3. Answers this question for each company: *"is it positioned to meaningfully benefit from the growth of the `{SUBSECTOR}` sub-sector, based on the products and services it offers or could reasonably offer? Meaningful means the benefit could become a major driver of the company's growth."*
4. After each chunk, saves the companies it kept from that chunk to its picks file (see Output), each with a one- or two-sentence reason. Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- It judges from FMP's description plus the model's own knowledge, which can be out of date or miss a business.
- A long list, such as networking's 277 companies, is judged in one session, and later companies can get less care.

#### Output
In `output/part1_potential_ai_companies/3_description_pass/`:
- `ai_description_picks_{subsector}.md`: one file per sub-sector, one line per kept company, as `SYMBOL:reason`. A company can be kept in several sub-sectors.

The model's reply gives the number of chunks read and companies kept.

### Step 4: Potential AI companies

#### What it's for
Checks the 12 picks files and merges them into one list: the potential AI companies, which Part 2 starts from.

#### How to run
```bash
python3 "AI Watchlist 2.0/potential_ai_companies.py"
```
- Run it once all 12 description pass sessions are done.

#### What it does
1. Reads the 12 picks files and `ai_keyword_match_all.csv`.
2. Checks every picks file (see Checks).
3. Writes one row per kept company. A company kept in several sub-sectors appears once, with all of them.

#### Checks
It stops, listing every problem, and writes nothing if:
- any of the 12 picks files is missing;
- a line is not `SYMBOL:reason`;
- a symbol was not matched for that sub-sector in step 2;
- a symbol appears twice in one file.

#### API calls
None.

#### Known limitations
None.

#### Output
`potential_ai_companies.csv`, at the top of `output/`: one row per kept company, with these columns:
- `symbol`, `company_name`, `industry`, `description`: from `ai_market_screen.csv`;
- `subsectors`: the sub-sectors that kept it, separated by ", ".

The reasons stay in the picks files.

It prints the number of potential AI companies and the number kept in each sub-sector.

## Part 2: Confirmed AI companies

Gathers each potential AI company's SEC filings, revenue figures and recent AI news. The model writes an account of its AI role from those sources, then judges from that account whether the role is substantial enough to keep. The kept companies are the confirmed AI companies.

### Step 5: AI role sources

#### What it's for
For each potential AI company, gathers what its SEC filings, revenue figures and recent news say about its AI role, into one source file the AI role read works from.

#### How to run
```bash
python3 "AI Watchlist 2.0/ai_role_sources.py" --potential
```
- Run it after step 4. It reads `potential_ai_companies.csv`. Needs `FMP_API_KEY`. Takes about 11 seconds a company.
- `--potential power` (or several, comma-separated, such as `--potential data,trust`) runs only the companies kept for at least one of those sub-sectors.
- To refetch specific companies, name them with their sub-sectors: `python3 "AI Watchlist 2.0/ai_role_sources.py" ANET=networking`. Use this while the read batches are under way, because a run with `--potential` rewrites `ai_role_read_batches.md` and clears its done marks.
- `--combine-only SYMBOL ...` rebuilds the source files from the part files already saved, with no fetching.

#### What it does
For each company, it runs three scripts, then combines their outputs.

1. **`ai_role_filings.py`, filing passages.**
   - Takes the latest annual report (10-K, 20-F or 40-F) and the latest 10-Q, when they exist. Foreign filers have no 10-Qs, so they get the annual report only. Filings older than two years are ignored. A company with neither is flagged "No SEC filings".
   - Searches each filing for AI-related terms:
     - the AI search (AI, artificial intelligence, machine learning, large language models, foundation models, superintelligence) runs for every company;
     - each physical sub-sector the company was kept for (processors, racks, memory, wafers, networking, cooling, power, electrical) runs its own search;
     - if it was kept for any digital sub-sector (runtime, trust, tools, data), all five digital searches run: Models and Inference, Runtime, Trust, Tools, Data.
   - Broad terms such as "DRAM" or "servers" count only when an AI or data center word appears within about three sentences (and at most 600 characters) of the match.
   - Each match keeps about 125 characters on either side, widened to whole sentences. Overlapping matches merge into one passage.
   - Passages are listed by filing, in document order, each tagged with the filing, the searches that found it and the matched terms, for example `[10-K, period ended 2026-09-03 | Memory | hbm; dram]`.
2. **`ai_role_revenue.py`, revenue breakdown.**
   - Reads the revenue figures tagged in each filing (inline XBRL), by segment, product and market, for every period the filing tags.
   - Each figure shows revenue in millions, its % of the company total, and growth against the same period a year earlier, all from the same filing.
   - Adds FMP's annual product breakdown for the last 3 years as a check. It's skipped if FMP's data is more than about a year older than the filing.
3. **`ai_role_news.py`, news.**
   - Fetches the last 13 weeks of FMP news, one request per week.
   - Keeps an article if its title or excerpt mentions an AI term or a major AI lab, hyperscaler or chip maker. A company's own name doesn't count for its own news.
   - Keeps up to 4 a week, newest first: title, source, date and excerpt, not the full article.
4. **Read batches.** With `--potential`, it also writes `ai_role_read_batches.md`: every potential AI company, in industry order, in batches of 10 (`BATCH_SIZE` in the script). Each batch is one AI role read session.

The source file puts the first three together under a header with the symbol and name, in this order: Description (from `potential_ai_companies.csv`), Revenue breakdown, Filing passages, News.

#### API calls
- **SEC EDGAR:**
  - `sec.gov/files/company_tickers.json`: ticker to SEC ID.
  - `data.sec.gov/submissions/CIK{id}.json`: the filing list.
  - `sec.gov/Archives/edgar/data/...`: each filing.
- **FMP:**
  - `revenue-product-segmentation`: one call per company.
  - `news/stock`: 13 calls per company, one per week.

#### Known limitations
- The filing searches find only the terms they list. AI work described in other words is missed.
- Companies without SEC filings, often foreign, get only their description, FMP revenue figures and news.
- The news covers 13 weeks and excerpts only, and FMP covers small companies far less than large ones.
- The revenue breakdown depends on how each company tags its filings, so it can be incomplete.
- News can include articles about a different company with a similar name, and FMP's figures can belong to the wrong company or disagree with the filings.

#### Output
In `output/part2_confirmed_ai_companies/5_ai_role_sources/`:
- `{SYMBOL}_ai_role_sources.md`: one per company, the file the AI role read reads.
- `ai_role_read_batches.md`: the read batches (see What it does).
- `parts/`: `{SYMBOL}_filings.md`, `{SYMBOL}_revenue.md` and `{SYMBOL}_news.md`, the three scripts' outputs that the source files are built from.

### Step 6: AI role read

#### What it's for
For each potential AI company, the model writes a factual account of its AI role from its source file: what it does in AI today, its other businesses, and what it is well positioned to do. It describes; it doesn't judge. Later steps work from this read alone, not the sources.

#### How to run
Give `AI Role Read Prompt.md` to the model. It does the first batch in `ai_role_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after step 5.

#### What it does
1. Reads `ai_role_read_batches.md` to find its batch.
2. Reads `AI Sub-Sectors.md` in full.
3. For each company in the batch, in order: reads its `{SYMBOL}_ai_role_sources.md` in full, then writes and saves its read before moving on. The read answers this question: *"what does the company do today, and what is it well positioned to do, across the AI sub-sectors?"*
4. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- Later steps see only the read, so anything the read misses or gets wrong carries forward.
- Thin sources (small companies, no SEC filings) make thin reads; the model's background knowledge fills some gaps but can be out of date.
- The batch size (10) hasn't been tested on every mix of companies. A batch where many companies have large source files, such as big chip or networking companies, could push the session toward its context limit or leave later reads with less care.

#### Output
In `output/part2_confirmed_ai_companies/6_ai_role_read/`:
- `{SYMBOL}_ai_role_read.md`: one per company, starting `# SYMBOL: Company Name`, with three sections:
  - What it does in AI today (up to 300 words);
  - Its other businesses (up to 150 words);
  - What it is well positioned to do in AI (up to 150 words).

The model's reply gives the batch number out of the total, the companies read, and the next batch.

### Step 7: AI role judge batches

#### What it's for
Checks that every potential AI company has a complete read, then splits the companies into batches for the AI role judge.

#### How to run
```bash
python3 "AI Watchlist 2.0/ai_role_judge_batches.py"
```
- Run it once every batch in `ai_role_read_batches.md` is marked done. It reads `potential_ai_companies.csv` and the reads.

#### What it does
1. Checks every company's read (see Checks).
2. Writes the judge batches: every potential AI company, in industry order, in batches of 30 (`JUDGE_BATCH_SIZE` in the script). Each batch is one AI role judge session.
3. Writes every read into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if any company's read:
- is missing;
- doesn't start with `# SYMBOL:`;
- doesn't have the three sections in order;
- has a section with no text.

#### API calls
None.

#### Known limitations
- It checks each read's form, not its quality.
- It can't tell a read from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.

#### Output
In `output/part2_confirmed_ai_companies/7_ai_role_judge_batches/`:
- `ai_role_judge_batches.md`: the judge batches (see What it does).
- `ai_role_reads_all.md`: every read, in industry order. For reference only; no later step uses it.

It prints the number of reads checked and the number of batches.

### Step 8: AI role judge

#### What it's for
For each potential AI company, the model decides from its read whether it belongs on a watchlist of AI companies, and in which sub-sectors its AI role sits.

#### How to run
Give `AI Role Judge Prompt.md` to the model. It does the first batch in `ai_role_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3."
- Run it after step 7.

#### What it does
1. Reads `ai_role_judge_batches.md` to find its batch.
2. Reads `AI Sub-Sectors.md` in full.
3. For each company in the batch, in order: reads its `{SYMBOL}_ai_role_read.md` in full, then decides and saves its judgment before moving on.
4. Each judgment answers this question: *"does it belong on a watchlist of AI companies? To answer it, ask: based on its AI Role read, does the company have a meaningful role in the AI sub-sectors today, or a credible path to meaningfully benefit from their growth, and in which sub-sectors? Meaningful means large enough to matter to the company as a whole."*

   It works through the question in two parts:
   - First, is the role real? Using AI is not a role.
   - Then, is it meaningful, or is there a credible path to making it so? Where the role is real but its size is unclear, it keeps the company.
5. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- It judges from the read and its own knowledge only, so it inherits any gaps in the read.
- Companies with thin reads, such as those without SEC filings, can be kept mainly on the model's own knowledge.
- The sub-sectors it assigns can shift between runs. In testing, the keep and drop calls held, but two of 8 companies gained a sub-sector on a rerun.
- The batch size (30) is an estimate of what the model judges well in one session, not a tested limit.
- Keeping companies whose role is real but unsized makes the list lean inclusive. That's by design: the growth step narrows it further.

#### Output
In `output/part2_confirmed_ai_companies/8_ai_role_judge/`:
- `{SYMBOL}_ai_role_judge.md`: one per company, starting `# SYMBOL: Company Name`, then three lines:
  - `Sub-sectors:` the sub-sectors where its role sits, separated by commas, or `none`;
  - `Decision:` keep or drop;
  - `Reason:` two to four sentences. Kept for review; later steps don't use it.

The model's reply gives the batch number out of the total, the number judged, kept and dropped, and the next batch.

### Step 9: Confirmed AI companies

#### What it's for
Checks every judgment and writes the confirmed AI companies: the kept list that later stages, starting with growth, narrow down.

#### How to run
```bash
python3 "AI Watchlist 2.0/confirmed_ai_companies.py"
```
- Run it once every batch in `ai_role_judge_batches.md` is marked done. It reads `potential_ai_companies.csv` and the judge files.

#### What it does
1. Checks every company's judge file (see Checks).
2. Writes the kept companies, with the judge's sub-sectors in place of the description pass's.
3. Writes every judgment into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if any company's judge file:
- is missing;
- doesn't start with `# SYMBOL:`;
- has a Sub-sectors, Decision or Reason line missing or empty;
- has a Decision other than keep or drop;
- names a sub-sector that isn't one of the 12.

#### API calls
None.

#### Known limitations
- It checks each judgment's form, not its quality.
- It can't tell a judgment from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.
- A reason written on the line below `Reason:` rather than on the same line is reported as empty, and the run stops.

#### Output
- `confirmed_ai_companies.csv`, at the top of `output/`: one row per kept company, with these columns:
  - `symbol`, `company_name`, `industry`, `description`: from `potential_ai_companies.csv`;
  - `subsectors`: the judge's sub-sectors, separated by ", ". Empty for a kept company with none.
- `ai_role_judged_all.md`, in `output/part2_confirmed_ai_companies/9_confirmed_ai_companies/`: every company's judge file (heading, Sub-sectors, Decision, Reason), in industry order. For reference only.

It prints the number judged, kept and dropped, and how many were kept with no sub-sector.

## Part 3: Growth

Narrows the confirmed AI companies by growth. The kept companies are the high growth potential AI companies.

Current growth gathers each company's sales, margin, acquisition and financing figures, and the model writes an account of how its sales are growing now.

Potential growth gathers each company's size, investment figures and filing passages on committed demand, investments and customer concentration. From these, and from the AI role and current growth reads, the model writes an account of how much sales growth each company has ahead of it from AI. A judge then keeps the companies with high potential for sales growth from AI.

### Step 10: Growth sources

#### What it's for
For each confirmed AI company, gathers what the current growth read works from: how its sales are growing, what's driving them, how much it invests and how the growth is financed, from FMP's figures, and what its filings say about contracted demand, investments and customer concentration. They go into one file per company.

#### How to run
```bash
python3 "AI Watchlist 2.0/growth_sources.py"
```
- Run it after step 9. It reads `confirmed_ai_companies.csv` and step 5's revenue tables. Needs `FMP_API_KEY`.
- To refetch specific companies, name them: `python3 "AI Watchlist 2.0/growth_sources.py" APH NVDA`. Named companies don't rewrite the batches file.

#### What it does
1. **Fetches each company's statements from FMP.** It takes the last 20 quarters and the last 6 fiscal years of income statements, and the last 8 quarters and the last 6 fiscal years of cash flow statements and balance sheets.
2. **Handles the reporting periods and two FMP errors.**
   - **How often the company reports.** If its latest two periods end more than 120 days apart, it reports every six months. Its periods are then half-years, and "the last four quarters" becomes the last two half-years wherever it appears below.
   - **A quarter that copies the year.** A quarterly cash flow statement identical to a fiscal year's is FMP filling the quarter with the year's figures. That quarter's cash flow figures show n/a.
   - **Out-of-date annual figures.** If FMP's latest fiscal year ends more than 15 months before the latest quarter, the annual figures are left out, with a note in the header. The figures from the quarters, the TTM included, stay.
3. **Searches the company's filings.** It takes the latest annual report (10-K, 20-F, or 40-F with its exhibits) and the latest 10-Q from SEC EDGAR, when they exist. Either one alone is enough, and filings older than two years are ignored. A company with none of these filings is flagged "No SEC filings". Three searches run for every company:
   - **Contracted demand:** demand already committed, such as backlog and remaining performance obligations, and signs that demand is outrunning supply, such as products sold out or on allocation.
   - **AI investments:** capital spending, new capacity and facilities, purchase commitments, and joint ventures and acquisitions tied to AI or data centers.
   - **Customer concentration:** how much of sales comes from the largest customers.

   Passages are listed by filing, in document order, each tagged with the filing, the searches that found it and the matched terms.
4. **Writes one file per company.** Every figure is in the company's reporting currency, and every period is labeled by the month it ends. A comparison is made only when its periods' end dates line up: a year apart, give or take 45 days. If a period is missing from FMP's data, the figure shows n/a instead. The file has:
   - **Sales and gross margin**, in three tables:
     - **Trailing-year growth.** Sales over the last four quarters (the trailing year, or TTM) against the four quarters before, for the windows ending at the latest quarter and at the same quarter one and two years earlier. Each window's acceleration is its growth minus the growth of the window a year earlier, in percentage points.
     - **Quarterly growth.** The last 8 quarters, each with:
       - its sales;
       - its growth against the same quarter a year earlier;
       - its acceleration, which is that growth minus the previous quarter's growth;
       - its gross margin, which is gross profit divided by sales.
     - **Annual sales and gross margin.** The last 5 fiscal years and the TTM, each with sales, growth against the year before, and gross margin. The TTM's growth is against the four quarters before it.
   - **Revenue breakdown.** Step 5's `{SYMBOL}_revenue.md`, copied as it is: revenue by segment, product and market from the filings, with FMP's product figures as a check.
   - **Acquisitions.** Cash spent buying businesses, net of the cash those businesses held, shown as a positive amount: an annual table (the last 5 fiscal years and the TTM) and a quarterly table (the last 8 quarters).
   - **Investment**, in an annual table (the last 5 fiscal years and the TTM) and a quarterly table (the last 8 quarters), each with:
     - capex, and capex as a % of sales;
     - D&A;
     - capex divided by D&A;
     - R&D, and R&D as a % of sales.
   - **How growth is financed**, in an annual table (the last 5 fiscal years and the TTM) and a quarterly table (the last 8 quarters), each with:
     - **free cash flow:** operating cash flow minus capital spending, summed over the four quarters for the TTM;
     - **net cash:** cash and short-term investments minus total debt (lease liabilities included), at the period's end. The TTM uses the latest quarter's. A negative figure means net debt;
     - **shares outstanding:** diluted weighted-average shares. The TTM uses the latest quarter's;
     - **share change:** the change in shares outstanding against the same period a year earlier.
   - **Filing passages.**
5. **Writes the read batches.** With no companies named, it writes `current_growth_read_batches.md` and `potential_growth_read_batches.md`, the same batches for each read: every company in `confirmed_ai_companies.csv`, in industry order, in batches of 10 (`BATCH_SIZE` in the script). The potential growth batches give each company's sub-sectors. Named companies don't rewrite them.

#### API calls
- **FMP:**
  - `income-statement` (quarterly and annual): two calls per company.
  - `cash-flow-statement` (quarterly and annual): two calls per company.
  - `balance-sheet-statement` (quarterly and annual): two calls per company.
- **SEC EDGAR:**
  - `sec.gov/files/company_tickers.json`: ticker to SEC ID.
  - `data.sec.gov/submissions/CIK{id}.json`: the filing list.
  - `sec.gov/Archives/edgar/data/...`: each filing.

#### Known limitations
- Growth is reported growth: sales from acquisitions and the effect of exchange rates are included, and the script doesn't separate them.
- Acquisitions are cash spent, so a deal paid in stock is missed.
- FMP's standardized figures can be wrong or patchy for some companies, especially foreign ones, and its quarterly and annual capex, D&A and R&D don't always agree.
- The revenue breakdown is step 5's, with its gaps. Its unit labels can show the filing's internal codes (for example `UREF_…`); the numbers are unaffected.
- The searches find only the terms they list, so disclosures worded differently are missed. The passages include risk-factor wording, which describes what could happen, not what has.
- Companies without SEC filings get the figures only.

#### Output
In `output/part3_growth/10_growth_sources/`:
- `{SYMBOL}_growth_sources.md`: one per company, the file the current growth read reads.
- `current_growth_read_batches.md` and `potential_growth_read_batches.md`: the read batches (see What it does).

It prints each company as written, or FAILED with the reason.

### Step 11: Current growth read

#### What it's for
For each confirmed AI company, the model writes a factual account of whether AI is driving substantial sales growth now or in the near term, and whether that growth can last. It describes; it doesn't judge. The current growth judge works from this read.

#### How to run
Give `Current Growth Read Prompt.md` to the model. It does the first batch in `current_growth_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after step 10.

#### What it does
1. Reads `current_growth_read_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_growth_sources.md` and its AI role read in full, then writes and saves its read before moving on. The read answers this question: *"Is AI driving substantial sales growth at the company now or in the near term, and can that growth last?"*

   It answers in four parts:
   - **How fast sales are growing:** how fast sales are growing today and what is driving it: annual and quarterly growth, whether it is speeding up or slowing down, which segments account for it, how it compares with the company's history, and how much is organic.
   - **Growth coming in the near term:** what growth is lined up for the next year or two: committed demand relative to sales, investment in capacity or products, demand ahead of supply, and the company's guidance.
   - **How much of the growth is AI:** how much of today's and the near term's growth comes from AI, either from supplying AI to others or from using AI to sell more of what the company already sells.
   - **Whether the growth can last:** whether anything supporting the growth may not last: higher prices, funding from debt or new shares, or dependence on a few customers.
3. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- The judge sees only the read, so anything the read misses or gets wrong carries forward.
- It also works from the AI role read, so that read's errors can carry into it.
- Where FMP's figures are inconsistent, the read says so and doesn't draw conclusions from them; those companies get thinner reads.
- It can miss acquisitions or misread figures.
- Not yet tested: the new four-part read, the batch size (10) and the word limits.

#### Output
In `output/part3_growth/11_current_growth_read/`:
- `{SYMBOL}_current_growth_read.md`: one per company, starting `# SYMBOL: Company Name`, with four sections:
  - How fast sales are growing (up to 300 words);
  - Growth coming in the near term (up to 200 words);
  - How much of the growth is AI (up to 200 words);
  - Whether the growth can last (up to 200 words).

The model's reply gives the batch number out of the total, the companies read, and the next batch.

### Step 12: Potential growth sources

#### What it's for
For each confirmed AI company, gathers what the potential growth read needs beyond the AI role and current growth reads: the company's size, how much it invests, and what its filings say about committed demand, investments and customer concentration. They go into one file per company.

#### How to run
```bash
python3 "AI Watchlist 2.0/potential_growth_sources.py"
```
- Run it after step 9. It reads `confirmed_ai_companies.csv`. Needs `FMP_API_KEY`.
- To refetch specific companies, name them: `python3 "AI Watchlist 2.0/potential_growth_sources.py" APH NVDA`. Named companies don't rewrite the batches file.

#### What it does
1. **Fetches each company's figures from FMP.** It takes the last 8 quarters and the last 5 fiscal years of income statements and cash flow statements, and the company profile, for market cap.
2. **Handles the reporting periods and two FMP errors.**
   - **How often the company reports.** If its latest two periods end more than 120 days apart, it reports every six months. Its periods are then half-years, and "the last four quarters" becomes the last two half-years.
   - **A quarter that copies the year.** A quarterly cash flow statement identical to a fiscal year's is FMP filling the quarter with the year's figures. That quarter's cash flow figures show n/a.
   - **Out-of-date annual figures.** If FMP's latest fiscal year ends more than 15 months before the latest quarter, the annual figures are left out, with a note in the header. The TTM, from the quarters, stays.
3. **Searches the company's filings.** It takes the latest annual report (10-K, 20-F or 40-F) and the latest 10-Q from SEC EDGAR, when they exist. Either one alone is enough, and filings older than two years are ignored. A company with neither is flagged "No SEC filings". Three searches run for every company:
   - **Contracted demand:**
     - demand already committed: backlog (but not backlog acquired with a business), remaining performance obligations (RPO), book-to-bill, bookings and order intake, non-cancelable orders, multiyear agreements, customer commitments, design wins, power purchase agreements, and customer deposits and advance payments;
     - signs that demand is outrunning supply: sold out, on allocation, supply- or capacity-constrained, extended lead times, and shortages or lead times named with a product such as memory, wafers, optical or chips.
   - **AI investments:**
     - capital spending named with an amount;
     - capacity expansion, new facilities, plants and fabs, production ramps, and greenfield and brownfield projects;
     - purchase commitments named with an amount;
     - joint ventures and acquisitions named with AI, data center, rack, networking, compute or server terms.
   - **Customer concentration:** customers accounting for a share of sales, top ten customers, customer concentration, largest customers.

   Each match keeps about 200 characters on either side, widened to whole sentences, and overlapping matches merge into one passage. Passages are listed by filing, in document order, each tagged with the filing, the searches that found it and the matched terms, for example `[10-K, period ended 2025-12-31 | Contracted demand | backlog]`.
4. **Writes one file per company.** Every amount is in the company's reporting currency, except market cap, and every period is labeled by the month it ends. The file has:
   - **A header:** the company's sub-sectors, the reporting currency and the latest period's end month, and the half-yearly and out-of-date notes where they apply.
   - **A legend:** how every figure in the file is calculated, with its formula, and cautions on reading them.
   - **Size:** sales over the last four quarters (TTM), in the reporting currency, and market cap on the day of the run, in the currency FMP gives (US dollars).
   - **Investment**, in an annual table (the last 5 fiscal years and the TTM) and a quarterly table (the last 8 quarters), each with:
     - capex, and capex as a % of sales;
     - D&A;
     - capex divided by D&A;
     - R&D, and R&D as a % of sales.

     Each TTM figure is the sum of the last four quarters, and it shows n/a if any of those quarters is missing.
   - **Filing passages.**
5. **Writes the read batches.** With no companies named, it writes `potential_growth_read_batches.md`: every company in `confirmed_ai_companies.csv`, in industry order, in batches of 10 (`BATCH_SIZE` in the script). Named companies don't rewrite it.

#### API calls
- **FMP:**
  - `income-statement` (quarterly and annual): two calls per company.
  - `cash-flow-statement` (quarterly and annual): two calls per company.
  - `profile`: one call per company.
- **SEC EDGAR:**
  - `sec.gov/files/company_tickers.json`: ticker to SEC ID.
  - `data.sec.gov/submissions/CIK{id}.json`: the filing list.
  - `sec.gov/Archives/edgar/data/...`: each filing.

#### Known limitations
- The searches find only the terms they list. Committed demand or investment plans described in other words are missed. The passages include risk-factor wording, which describes what could happen, not what has.
- FMP's quarterly and annual capex, D&A and R&D don't always agree. In a scan of every confirmed AI company, a fiscal year's quarters and FMP's annual figure differed by more than 2% in 169 cases, mostly capex and D&A. The script handles only a quarter that copies the year and out-of-date annual figures.
- Companies without SEC filings get the figures only.

#### Output
In `output/part3_growth/12_potential_growth_sources/`:
- `{SYMBOL}_potential_growth_sources.md`: one per company, the file the potential growth read reads.
- `potential_growth_read_batches.md`: the read batches (see What it does).

It prints each company as written, or FAILED with the reason.

### Step 13: Potential growth read

#### What it's for
For each confirmed AI company, the model writes an account of how much sales growth it has ahead of it from AI: its AI growth opportunity, how much of it the company is already capturing, and how much is still ahead. It describes; it doesn't judge. The judge that follows decides from it which companies have high growth potential.

#### How to run
Give `Potential Growth Read Prompt.md` to the model. It does the first batch in `potential_growth_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after steps 11 and 12.

#### What it does
1. Reads `potential_growth_read_batches.md` to find its batch.
2. Reads `AI Sub-Sectors.md` in full.
3. For each company in the batch, in order: reads its AI role read, its current growth read and its `{SYMBOL}_potential_growth_sources.md` in full, then writes and saves its read before moving on. The read answers this question: *"How much sales growth does the company have ahead of it from AI?"*

   It answers in three parts:
   - **Its AI growth opportunity:** how much AI growth could reach the company, given the sub-sectors it is in and where it sits in them.
   - **The growth it's capturing now:** how much of that opportunity it is already capturing in its sales, separating AI growth from total growth.
   - **The growth still ahead:** how much is still ahead, weighing the company's size, whether today's growth can last, growth already locked in, and what it is building.
4. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- It works from the two earlier reads, not their sources, so anything they miss or get wrong carries into it.
- Anything this read misses or gets wrong carries forward to the judge.
- Not yet tested: the batch size (10) and the word limits.

#### Output
In `output/part3_growth/13_potential_growth_read/`:
- `{SYMBOL}_potential_growth_read.md`: one per company, starting `# SYMBOL: Company Name`, with three sections:
  - Its AI growth opportunity (up to 250 words);
  - The growth it's capturing now (up to 250 words);
  - The growth still ahead (up to 400 words).

The model's reply gives the batch number out of the total, the companies read, and the next batch.

### Step 14: Potential growth judge batches

#### What it's for
Checks that every confirmed AI company has a complete potential growth read, then splits the companies into batches for the potential growth judge.

#### How to run
```bash
python3 "AI Watchlist 2.0/potential_growth_judge_batches.py"
```
- Run it once every batch in `potential_growth_read_batches.md` is marked done. It reads `confirmed_ai_companies.csv` and the reads.

#### What it does
1. Checks every company's read (see Checks).
2. Writes the judge batches: every confirmed AI company, in industry order, in batches of 30 (`BATCH_SIZE` in the script). Each batch is one potential growth judge session.
3. Writes every read into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if any company's read:
- is missing;
- doesn't start with `# SYMBOL:`;
- doesn't have the three sections in order;
- has a section with no text.

#### API calls
None.

#### Known limitations
- It checks each read's form, not its quality.
- It can't tell a read from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.

#### Output
In `output/part3_growth/14_potential_growth_judge_batches/`:
- `potential_growth_judge_batches.md`: the judge batches (see What it does).
- `potential_growth_reads_all.md`: every read, in industry order. For reference only; no later step uses it.

It prints the number of reads checked and the number of batches.

### Step 15: Potential growth judge

#### What it's for
For each confirmed AI company, the model decides from its potential growth read whether it has high potential for sales growth from AI. The companies it keeps form the next tier. It doesn't judge valuation or financial status; later steps do.

#### How to run
Give `Potential Growth Judge Prompt.md` to the model. It does the first batch in `potential_growth_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after step 14.

#### What it does
1. Reads `potential_growth_judge_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_potential_growth_read.md` in full, then decides and saves its judgment before moving on. Each judgment answers this question: *"Does the company have high potential for sales growth from AI?"* High means the AI growth still ahead of the company is large enough to drastically increase its total sales.

   In deciding, it:
   - judges the growth the company could add to its sales, not the company's size;
   - treats fast growth today as evidence the company can capture its opportunity, but decides on the growth still ahead;
   - counts only the part of today's growth that can last.
3. Marks the batch done.

It judges from the read alone. Points the read marks "(background knowledge)" keep the label.

#### Known limitations
- It judges from the read only, so it inherits any gaps in the read. A company whose read is too thin to show high potential is dropped.
- "Drastically" is left to the model, with no number. How strict the judge is will be checked against its results.
- Each batch holds up to 30 companies from the same industries, so the judge could compare them with each other, or judge the later ones less carefully.

#### Output
In `output/part3_growth/15_potential_growth_judge/`:
- `{SYMBOL}_potential_growth_judge.md`: one per company, starting `# SYMBOL: Company Name`, then two lines:
  - `Decision:` keep or drop;
  - `Reason:` three to five sentences.

The model's reply gives the batch number out of the total, the number judged, kept and dropped, and the next batch.

### Step 16: High growth potential AI companies

#### What it's for
Checks every potential growth judgment and writes the high growth potential AI companies: the kept list, which is the next tier.

#### How to run
```bash
python3 "AI Watchlist 2.0/high_growth_potential_ai_companies.py"
```
- Run it once every batch in `potential_growth_judge_batches.md` is marked done. It reads `confirmed_ai_companies.csv` and the judge files.

#### What it does
1. Checks every company's judge file (see Checks).
2. Writes the kept companies, with the columns of `confirmed_ai_companies.csv`.
3. Writes every judgment into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if any company's judge file:
- is missing;
- doesn't start with `# SYMBOL:`;
- has a Decision or Reason line missing or empty;
- has a Decision other than keep or drop.

#### API calls
None.

#### Known limitations
- It checks each judgment's form, not its quality.
- It can't tell a judgment from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.
- A reason written on the line below `Reason:` rather than on the same line is reported as empty, and the run stops.

#### Output
- `high_growth_potential_ai_companies.csv`, at the top of `output/`: one row per kept company, with the columns of `confirmed_ai_companies.csv`: `symbol`, `company_name`, `industry`, `description`, `subsectors`.
- `potential_growth_judged_all.md`, in `output/part3_growth/16_high_growth_potential_ai_companies/`: every company's judge file (heading, Decision, Reason), in industry order. For reference only.

It prints the number judged, kept and dropped.
