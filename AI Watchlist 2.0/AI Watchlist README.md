# AI Watchlist 2.0

This pipeline searches the entire US stock market for AI investment opportunities. It finds every company with a meaningful role in AI, across the whole AI value chain, and judges each one on the questions that matter to an investor: is AI driving its growth, can it pay for that growth, and is that growth already in the price?

- **AI role:** from every stock on US exchanges, it finds the companies with a meaningful role in AI, from chips to software, confirmed from their filings, revenue and news.
- **Growth:** it keeps those whose growth from AI is high now, or could become high.
- **Funding:** it judges whether each can pay for its own growth, even in a downturn, and keeps those that don't depend on raising new money soon.
- **Valuation:** it judges whether the share price already reflects the company's current and potential growth, and keeps those whose price is in line with or below at least one of them.

The result is the investable AI companies: one table of every answer, with a written account of the evidence behind it, to help decide which companies to prioritize.

## Map

**Part 1: Potential AI companies.** AI isn't one industry. It runs through a whole value chain, split here into 12 sub-sectors, described in `AI Sub-Sectors.md`. The physical sub-sectors are the hardware AI runs on, from processors and memory to the power that runs data centers. The digital sub-sectors are what AI agents need to do real work, from the data that gives models context to the controls that make agents safe to trust. This part casts a wide net across all 12, keeping every company that might have a substantial role in AI. The kept companies are the potential AI companies.

The screen starts from every stock on US exchanges and keeps companies of real size and growth: at least $1B in market cap, $1M in daily trading, $10M in yearly sales and 10% sales growth, outside a few excluded industries such as banks, REITs and biotech. Each sub-sector's candidates are gathered by their industry or by keywords in their description, and the model keeps those positioned to meaningfully benefit from that sub-sector's growth, judging from their descriptions.

1. AI market screen (script) → `ai_market_screen.csv`
2. AI sub-sector keyword match (script)
3. AI description pass (prompt, one session per sub-sector)
4. Potential AI companies (script) → `potential_ai_companies.csv`

**Part 2: Confirmed AI companies.** A short company description can't show how much of a business AI really is. This part tests each potential AI company against the evidence, and a judge keeps the companies whose role in AI is real and meaningful: large enough to matter to the company as a whole, or on a credible path to it. The kept companies are the confirmed AI companies, each placed in the sub-sectors where its role sits.

The evidence comes from three sources: the company's latest SEC filings, its revenue broken down by segment, product and market, and its last three months of news. From the filings and the news, only the passages and articles relevant to AI are kept. From these, the model writes an account of the company's AI role: what it does in AI today and what it is well positioned to do. The account also covers its other businesses, so the judge can see how large AI is, or could become, against the company as a whole.

5. AI role sources (script)
6. AI role read (prompt, one session per batch)
7. AI role judge batches (script)
8. AI role judge (prompt, one session per batch)
9. Confirmed AI companies (script) → `confirmed_ai_companies.csv`

**Part 3: Growth.** A meaningful role in AI doesn't guarantee growth. This part finds the companies where AI is actually moving the numbers, or could, through two lenses that can overlap: current growth and potential growth. A judge answers each lens's question for every company, and a company either judge says yes to is kept. The kept companies are the high growth AI companies.

Current growth looks for growth that already shows in the results, or is already lined up. It separates growth that AI is driving from growth with other causes, and growth that can last from a short-lived spike. From each company's sales, margin, acquisition, investment and financing figures, its filings on contracted demand, investments and customer concentration, and its AI role read, the model writes an account of whether AI is driving substantial sales growth now or in the near term, and whether that growth can last.

Potential growth looks past what already shows, so the biggest opportunities aren't missed just because they haven't reached the sales figures yet. From the AI role and current growth reads and the AI sub-sectors, the model writes an account of whether AI could drastically increase the company's sales.

10. Growth sources (script)
11. Current growth read (prompt, one session per batch)
12. Potential growth read (prompt, one session per batch)
13. Growth judge batches (script)
14. Current and potential growth judges (a prompt for each, one session per batch)
15. High growth AI companies (script) → `high_growth_ai_companies.csv`

**Part 4: Funding and valuation.** Strong growth is only half the picture. For every high growth AI company, this part asks the two questions that turn a growth story into an investment case: can the company pay for its growth, and is that growth already in the price? Two judges answer for every company, and a company is kept if it doesn't depend on raising new money, and its price is in line with or below at least one view of its growth, current or potential. The kept companies are the investable AI companies.

Funding asks whether the company can keep funding its own growth from the cash its business generates, in good times and in a downturn. A company that pays its own way can keep growing whatever markets do; one that depends on raising money can be stalled by a downturn, or dilute its shareholders along the way. From its sales, cash flow, investment, balance sheet and debt figures, the model writes an account of how its growth is paid for, and whether that would hold up.

Valuation asks what the gap is between the company's price and its growth. A great company can still be a poor investment if its price assumes more growth than it can deliver, and an overlooked one can be priced for far less. From its price, multiples and margins, and both growth reads, the model writes an account of what the price assumes, against current growth and against potential growth.

16. Funding and valuation sources (a script for each, run at the same time)
17. Funding and valuation reads (a prompt for each, one session per batch, run at the same time)
18. Funding and valuation judge batches (script)
19. Funding and valuation judges (a prompt for each, one session per batch, run at the same time)
20. Investable AI companies (script) → `investable_ai_companies.csv`

**Part 5: Priority.** *To be written.*

21. Deal sources (script)
22. Deal facts (prompt, one session)
23. Deal check (script)

## Running it
- Run the steps in order. Each step's How to run says when it can start. Where a step has more than one piece, the pieces can run at the same time.
- Run scripts from the repository root, as `python3 "AI Watchlist 2.0/{script}"`. The scripts that fetch data need the `FMP_API_KEY` environment variable: those in the **AI market screen**, **AI role sources**, **Growth sources**, **Funding and valuation sources**, and **Deal sources** steps.
- For prompt steps, give the prompt file to the model. It also runs its commands from the repository root.
- `AI Sub-Sectors.md`, at the repository root, is read by the **AI description pass**, **AI role read**, **AI role judge** and **Potential growth read** steps.
- Everything is written to `AI Watchlist 2.0/output/`. Every script takes `--out DIR` to write somewhere else.
- **Before a full rerun, move or delete the old `output/` folder.** Some steps can't tell an old run's files from new ones.

## Output layout
- **At the top of `output/`:** the five lists.
  - `ai_market_screen.csv`
  - `potential_ai_companies.csv`
  - `confirmed_ai_companies.csv`
  - `high_growth_ai_companies.csv`
  - `investable_ai_companies.csv`
- **`part1_potential_ai_companies/`**
  - `keyword_match/`
  - `description_pass/`
- **`part2_confirmed_ai_companies/`**
  - `ai_role_sources/` (with `parts/`)
  - `ai_role_read/`
  - `ai_role_judge_batches/`
  - `ai_role_judge/`
  - `confirmed_ai_companies/`
- **`part3_growth/`**
  - `growth_sources/`
  - `current_growth_read/`
  - `potential_growth_read/`
  - `growth_judge_batches/`
  - `current_growth_judge/`
  - `potential_growth_judge/`
  - `high_growth_ai_companies/`
- **`part4_funding_valuation/`**
  - `funding_sources/`
  - `valuation_sources/`
  - `funding_read/`
  - `valuation_read/`
  - `funding_valuation_judge_batches/`
  - `funding_judge/`
  - `valuation_judge/`
  - `investable_ai_companies/`
- **`part5_priority/`**
  - `deal_sources/`
  - `deal_facts/`
  - `deal_check/`

Each step's Output section lists its files.

## Part 1: Potential AI companies

AI isn't one industry. It runs through a whole value chain, split here into 12 sub-sectors, described in `AI Sub-Sectors.md`. The physical sub-sectors are the hardware AI runs on, from processors and memory to the power that runs data centers. The digital sub-sectors are what AI agents need to do real work, from the data that gives models context to the controls that make agents safe to trust. This part casts a wide net across all 12, keeping every company that might have a substantial role in AI. The kept companies are the potential AI companies.

The screen starts from every stock on US exchanges and keeps companies of real size and growth: at least $1B in market cap, $1M in daily trading, $10M in yearly sales and 10% sales growth, outside a few excluded industries such as banks, REITs and biotech. Each sub-sector's candidates are gathered by their industry or by keywords in their description, and the model keeps those positioned to meaningfully benefit from that sub-sector's growth, judging from their descriptions.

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
- Run it after the **AI market screen** step. It reads `ai_market_screen.csv`.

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
In `output/part1_potential_ai_companies/keyword_match/`:
- `ai_keyword_match_{subsector}.md`: 12 files, one per sub-sector. These are what the model reads in the **AI description pass** step. Each company is one entry, sorted by industry, then company name: a tag `[SYMBOL | Company Name | Industry | matches]` followed by its description. A company matched by its industry alone is tagged `no match`.
- `ai_keyword_match_all.csv`: one row per matched company. The **Potential AI companies** step uses it to check the picks. Its columns:
  - `symbol`, `company_name`, `industry`, `description`: from `ai_market_screen.csv`;
  - `subsectors`: the sub-sectors it matched, separated by ", ";
  - `why`: why it matched each one (its industry, or the searches and terms that matched).

It prints the number matched in each sub-sector, split by industry and by search, and the total.

### Step 3: AI description pass

#### What it's for
Decides which matched companies might have a substantial role in AI, judging one sub-sector at a time from each company's description. The companies it keeps become the potential AI companies.

#### How to run
Give `AI Description Pass Prompt.md` to the model with one sub-sector name. Run one session for each of the 12 names: `networking`, `power`, `electrical`, `wafers`, `cooling`, `data`, `trust`, `runtime`, `processors`, `racks`, `memory`, `tools`. These are the sub-sectors in `AI Sub-Sectors.md`, and the **AI sub-sector keyword match** step made one list for each.
- Run the sessions after the **AI sub-sector keyword match** step. They can run in parallel, since each reads and writes only its own sub-sector's files.

#### What it does
1. Reads the sub-sector's section of `AI Sub-Sectors.md`.
2. Reads that sub-sector's keyword-match list, `ai_keyword_match_{subsector}.md`, in full.
3. Answers this question for each company: *"is it positioned to meaningfully benefit from the growth of the `{SUBSECTOR}` sub-sector, based on the products and services it offers or could reasonably offer? Meaningful means the benefit could become a major driver of the company's growth."*
4. After each chunk, saves the companies it kept from that chunk to its picks file (see Output), each with a one- or two-sentence reason. Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- It judges from FMP's description plus the model's own knowledge, which can be out of date or miss a business.
- A long list, such as networking's 277 companies, is judged in one session, and later companies can get less care.

#### Output
In `output/part1_potential_ai_companies/description_pass/`:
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
- a symbol was not matched for that sub-sector in the **AI sub-sector keyword match** step;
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

A short company description can't show how much of a business AI really is. This part tests each potential AI company against the evidence, and a judge keeps the companies whose role in AI is real and meaningful: large enough to matter to the company as a whole, or on a credible path to it. The kept companies are the confirmed AI companies, each placed in the sub-sectors where its role sits.

The evidence comes from three sources: the company's latest SEC filings, its revenue broken down by segment, product and market, and its last three months of news. From the filings and the news, only the passages and articles relevant to AI are kept. From these, the model writes an account of the company's AI role: what it does in AI today and what it is well positioned to do. The account also covers its other businesses, so the judge can see how large AI is, or could become, against the company as a whole.

### Step 5: AI role sources

#### What it's for
For each potential AI company, gathers what its SEC filings, revenue figures and recent news say about its AI role, into one source file the AI role read works from.

#### How to run
```bash
python3 "AI Watchlist 2.0/ai_role_sources.py" --potential
```
- Run it after the **Potential AI companies** step. It reads `potential_ai_companies.csv`. Needs `FMP_API_KEY`. Takes about 11 seconds a company.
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
In `output/part2_confirmed_ai_companies/ai_role_sources/`:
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
- Run it after the **AI role sources** step.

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
In `output/part2_confirmed_ai_companies/ai_role_read/`:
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
In `output/part2_confirmed_ai_companies/ai_role_judge_batches/`:
- `ai_role_judge_batches.md`: the judge batches (see What it does).
- `ai_role_reads_all.md`: every read, in industry order. For reference only; no later step uses it.

It prints the number of reads checked and the number of batches.

### Step 8: AI role judge

#### What it's for
For each potential AI company, the model decides from its read whether it has a meaningful role in AI, and in which sub-sectors that role sits.

#### How to run
Give `AI Role Judge Prompt.md` to the model. It does the first batch in `ai_role_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3."
- Run it after the **AI role judge batches** step.

#### What it does
1. Reads `ai_role_judge_batches.md` to find its batch.
2. Reads `AI Sub-Sectors.md` in full.
3. For each company in the batch, in order: reads its `{SYMBOL}_ai_role_read.md` in full, then decides and saves its judgment before moving on.
4. Each judgment answers this question: *"does it have a meaningful role in the AI sub-sectors today, or a credible path to meaningfully benefit from their growth, and in which sub-sectors? Meaningful means large enough to matter to the company as a whole."*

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
In `output/part2_confirmed_ai_companies/ai_role_judge/`:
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
- `ai_role_judged_all.md`, in `output/part2_confirmed_ai_companies/confirmed_ai_companies/`: every company's judge file (heading, Sub-sectors, Decision, Reason), in industry order. For reference only.

It prints the number judged, kept and dropped, and how many were kept with no sub-sector.

## Part 3: Growth

A meaningful role in AI doesn't guarantee growth. This part finds the companies where AI is actually moving the numbers, or could, through two lenses that can overlap: current growth and potential growth. A judge answers each lens's question for every company, and a company either judge says yes to is kept. The kept companies are the high growth AI companies.

Current growth looks for growth that already shows in the results, or is already lined up. It separates growth that AI is driving from growth with other causes, and growth that can last from a short-lived spike. From each company's sales, margin, acquisition, investment and financing figures, its filings on contracted demand, investments and customer concentration, and its AI role read, the model writes an account of whether AI is driving substantial sales growth now or in the near term, and whether that growth can last.

Potential growth looks past what already shows, so the biggest opportunities aren't missed just because they haven't reached the sales figures yet. From the AI role and current growth reads and the AI sub-sectors, the model writes an account of whether AI could drastically increase the company's sales.

### Step 10: Growth sources

#### What it's for
For each confirmed AI company, gathers what the current growth read works from: how its sales are growing, what's driving them, how much it invests and how the growth is financed, from FMP's figures, and what its filings say about contracted demand, investments and customer concentration. They go into one file per company.

#### How to run
```bash
python3 "AI Watchlist 2.0/growth_sources.py"
```
- Run it after the **Confirmed AI companies** step. It reads `confirmed_ai_companies.csv` and the revenue tables from the **AI role sources** step. Needs `FMP_API_KEY`.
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
   - **Revenue breakdown.** The `{SYMBOL}_revenue.md` from the **AI role sources** step, copied as it is: revenue by segment, product and market from the filings, with FMP's product figures as a check.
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
- The revenue breakdown comes from the **AI role sources** step, with its gaps. Its unit labels can show the filing's internal codes (for example `UREF_…`); the numbers are unaffected.
- The searches find only the terms they list, so disclosures worded differently are missed. The passages include risk-factor wording, which describes what could happen, not what has.
- Companies without SEC filings get the figures only.

#### Output
In `output/part3_growth/growth_sources/`:
- `{SYMBOL}_growth_sources.md`: one per company, the file the current growth read reads.
- `current_growth_read_batches.md` and `potential_growth_read_batches.md`: the read batches (see What it does).

It prints each company as written, or FAILED with the reason.

### Step 11: Current growth read

#### What it's for
For each confirmed AI company, the model writes a factual account of whether AI is driving substantial sales growth now or in the near term, and whether that growth can last. It describes; it doesn't judge. Later steps, starting with the potential growth read, work from this read.

#### How to run
Give `Current Growth Read Prompt.md` to the model. It does the first batch in `current_growth_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Growth sources** step.

#### What it does
1. Reads `current_growth_read_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_growth_sources.md` and its AI role read in full, then writes and saves its read before moving on. The read answers this question: *"Is AI driving substantial sales growth at the company now or in the near term, and can that growth last?"*

   It answers in four parts:
   - **How fast sales are growing:** how fast sales are growing today, and what is driving it.
   - **Growth coming in the near term:** what growth is lined up for the next year or two.
   - **How much of the growth is AI:** how much of the growth comes from AI.
   - **Whether the growth can last:** whether what supports the growth may not last.
3. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- The judge sees only the read, so anything the read misses or gets wrong carries forward.
- It also works from the AI role read, so that read's errors can carry into it.
- Where FMP's figures are inconsistent, the read says so and doesn't draw conclusions from them; those companies get thinner reads.
- It can miss acquisitions or misread figures.

#### Output
In `output/part3_growth/current_growth_read/`:
- `{SYMBOL}_current_growth_read.md`: one per company, starting `# SYMBOL: Company Name`, then a `Sales TTM:` line with the TTM sales, currency and latest period, then four sections:
  - How fast sales are growing (up to 300 words);
  - Growth coming in the near term (up to 200 words);
  - How much of the growth is AI (up to 200 words);
  - Whether the growth can last (up to 200 words).

The model's reply gives the batch number out of the total, the companies read, and the next batch.

### Step 12: Potential growth read

#### What it's for
For each confirmed AI company, the model reasons about whether AI could drastically increase its sales, looking beyond the growth that already shows. Later steps work from this read.

#### How to run
Give `Potential Growth Read Prompt.md` to the model. It does the first batch in `potential_growth_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Current growth read** step.

#### What it does
1. Reads `potential_growth_read_batches.md` to find its batch and each company's sub-sectors.
2. Reads `AI Sub-Sectors.md` in full.
3. For each company in the batch, in order: reads its AI role read and its current growth read in full, then writes and saves its read before moving on. The read answers this question: *"Could AI drastically increase the company's sales?"* It extrapolates: the current growth read covers the growth that already shows, and this read reasons beyond it.

   It answers in four parts:
   - **The AI opportunity:** what upside AI is creating in the company's sub-sectors, and how well positioned the company is to benefit.
   - **Ability to execute:** whether the company could build what benefiting from AI would take.
   - **Impact on sales:** how much AI could add to the company's sales.
   - **Timing:** when AI growth could show in the company's sales.
4. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- It works from the two earlier reads, not their sources, so anything they miss or get wrong carries into it.
- The model's own knowledge, which the read draws on more than the earlier reads do, can be out of date.

#### Output
In `output/part3_growth/potential_growth_read/`:
- `{SYMBOL}_potential_growth_read.md`: one per company, starting `# SYMBOL: Company Name`, with four sections:
  - The AI opportunity (up to 300 words);
  - Ability to execute (up to 300 words);
  - Impact on sales (up to 200 words);
  - Timing (up to 200 words).

The model's reply gives the batch number out of the total, the companies read, the files written, and the next batch.

### Step 13: Growth judge batches

#### What it's for
Checks that every confirmed AI company has a complete current growth read and potential growth read, then splits the companies into batches for the two growth judges.

#### How to run
```bash
python3 "AI Watchlist 2.0/growth_judge_batches.py"
```
- Run it once every batch in `current_growth_read_batches.md` and `potential_growth_read_batches.md` is marked done. It reads `confirmed_ai_companies.csv` and both sets of reads.

#### What it does
1. Checks every company's two reads (see Checks).
2. Writes the judge batches: every confirmed AI company, in industry order, in batches of 30 (`BATCH_SIZE` in the script). It writes the same batches into one file for each judge. Each batch is one judge session.
3. Writes every read of each kind into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if either of a company's reads:
- is missing;
- doesn't start with `# SYMBOL:`;
- doesn't have its four sections in order;
- has a section with no text.

#### API calls
None.

#### Known limitations
- It checks each read's form, not its quality.
- It can't tell a read from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.

#### Output
In `output/part3_growth/growth_judge_batches/`:
- `current_growth_judge_batches.md` and `potential_growth_judge_batches.md`: the judge batches (see What it does).
- `current_growth_reads_all.md` and `potential_growth_reads_all.md`: every read of each kind, in industry order. For reference only; no later step uses them.

It prints the number of companies checked and the number of batches.

### Step 14: Current and potential growth judges

Two prompts, each answering one lens's question from that lens's read. Neither needs the other, so they can run at the same time. Neither judges funding or valuation; the **Funding and valuation judges** step does.

#### Current growth judge

##### What it's for
For each confirmed AI company, the model answers the current growth question from the current growth read, with `yes`, `yes, multiplying` or `no`.

##### How to run
Give `Current Growth Judge Prompt.md` to the model. It does the first batch in `current_growth_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Growth judge batches** step.

##### What it does
1. Reads `current_growth_judge_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_current_growth_read.md` in full, then decides and saves its judgment before moving on. It answers *"Is AI driving substantial sales growth at the company now or in the near term, and can that growth last?"* with one of three answers:
   - `yes`: AI is a main reason the company's sales are growing substantially now or in the near term, and the growth can last.
   - `yes, multiplying`: a `yes` where AI is changing the company's trajectory, with sales multiplying rather than just growing faster.
   - `no`: the company's sales are not growing substantially now or in the near term, AI is not a main reason, or the growth may not last.
3. Marks the batch done.

It judges from the read alone.

##### Known limitations
- It judges from the read only, so it inherits any gaps in the read.
- Where AI is a real but partial driver of growth, whether it is a main reason is a close call, and the answer can differ between runs.
- Each batch holds up to 30 companies from the same industries, so the judge could compare them with each other, or judge the later ones less carefully. The prompt warns against both.

##### Output
In `output/part3_growth/current_growth_judge/`:
- `{SYMBOL}_current_growth_judge.md`: one per company, starting `# SYMBOL: Company Name`, then two lines:
  - `Decision:` `yes`, `yes, multiplying` or `no`;
  - `Reason:` three to five sentences explaining the decision.

The model's reply gives the batch number out of the total, the number judged, how many got each answer, and the next batch.

#### Potential growth judge

##### What it's for
For each confirmed AI company, the model answers the potential growth question from the potential growth read, with `yes`, `yes, multiplying` or `no`.

##### How to run
Give `Potential Growth Judge Prompt.md` to the model. It does the first batch in `potential_growth_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Growth judge batches** step.

##### What it does
1. Reads `potential_growth_judge_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_potential_growth_read.md` in full, then decides and saves its judgment before moving on. It answers *"Could AI drastically increase the company's sales?"* with one of three answers:
   - `yes`: AI could drastically increase the company's sales, changing how fast they grow and making them much larger than they are today.
   - `yes, multiplying`: a `yes` where AI could change the company's trajectory, taking its sales to more than double what they are today.
   - `no`: AI could add to the company's sales, but not drastically, or not at all.
3. Marks the batch done.

It judges from the read alone.

##### Known limitations
- It judges from the read only, so it inherits any gaps in the read.
- The line between `yes` and `no` has no fixed size. Where AI could add roughly 20% to 50% to sales, the answer can differ between runs.
- Each batch holds up to 30 companies from the same industries, so the judge could compare them with each other, or judge the later ones less carefully. The prompt warns against both.

##### Output
In `output/part3_growth/potential_growth_judge/`:
- `{SYMBOL}_potential_growth_judge.md`: one per company, starting `# SYMBOL: Company Name`, then two lines:
  - `Decision:` `yes`, `yes, multiplying` or `no`;
  - `Reason:` three to five sentences explaining the decision.

The model's reply gives the batch number out of the total, the number judged, how many got each answer, and the next batch.

### Step 15: High growth AI companies

#### What it's for
Checks every judgment from both growth judges and writes the high growth AI companies: every confirmed AI company that either judge said yes to, with both judges' answers.

#### How to run
```bash
python3 "AI Watchlist 2.0/high_growth_ai_companies.py"
```
- Run it once every batch in `current_growth_judge_batches.md` and `potential_growth_judge_batches.md` is marked done. It reads `confirmed_ai_companies.csv` and both sets of judge files.

#### What it does
1. Checks every company's two judge files (see Checks).
2. Writes every company with both answers, for reference, and the kept companies: those with an answer other than `no` from either judge.
3. Writes every judgment of each kind into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if either of a company's judge files:
- is missing;
- doesn't start with `# SYMBOL:`;
- has a Decision or Reason line missing or empty;
- has a Decision other than `yes`, `yes, multiplying` or `no`.

#### API calls
None.

#### Known limitations
- It checks each judgment's form, not its quality.
- It can't tell a judgment from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.
- A reason written on the line below `Reason:` rather than on the same line is reported as empty, and the run stops.

#### Output
- `high_growth_ai_companies.csv`, at the top of `output/`: one row per kept company, in industry order, with these columns:
  - `symbol`, `company_name`, `industry`, `subsectors`: from `confirmed_ai_companies.csv`;
  - `current_growth` and `potential_growth`: each judge's answer.
- `growth_judged_all.csv`, in `output/part3_growth/high_growth_ai_companies/`: every confirmed AI company, with the same columns. For reference only.
- `current_growth_judged_all.md` and `potential_growth_judged_all.md`, in the same folder: every company's judge file for each judge (heading, Decision, Reason), in industry order. For reference only.

It prints the number judged, the number kept and how many of those were kept on both lenses, and for each judge, how many got each answer.

## Part 4: Funding and valuation

Strong growth is only half the picture. For every high growth AI company, this part asks the two questions that turn a growth story into an investment case: can the company pay for its growth, and is that growth already in the price? Two judges answer for every company, and a company is kept if it doesn't depend on raising new money, and its price is in line with or below at least one view of its growth, current or potential. The kept companies are the investable AI companies.

Funding asks whether the company can keep funding its own growth from the cash its business generates, in good times and in a downturn. A company that pays its own way can keep growing whatever markets do; one that depends on raising money can be stalled by a downturn, or dilute its shareholders along the way. From its sales, cash flow, investment, balance sheet and debt figures, the model writes an account of how its growth is paid for, and whether that would hold up.

Valuation asks what the gap is between the company's price and its growth. A great company can still be a poor investment if its price assumes more growth than it can deliver, and an overlooked one can be priced for far less. From its price, multiples and margins, and both growth reads, the model writes an account of what the price assumes, against current growth and against potential growth.

### Step 16: Funding and valuation sources

Two scripts, each gathering the sources for one read: the **Funding read** and the **Valuation read**. Neither needs the other, so they can run at the same time.

#### Funding sources
##### What it's for
For each high growth AI company, gathers what the funding read works from: its sales and gross margin, the cash it generates, what it invests, its balance sheet and funding, and its debt and runway, all from FMP's figures. They go into one file per company.

##### How to run
```bash
python3 "AI Watchlist 2.0/funding_sources.py"
```
- Run it after the **High growth AI companies** step. It reads `high_growth_ai_companies.csv`. Needs `FMP_API_KEY`.
- To refetch specific companies, name them: `python3 "AI Watchlist 2.0/funding_sources.py" APH NVDA`. Named companies don't rewrite the batches file.

##### What it does
1. **Fetches each company's statements from FMP.** It takes the last 12 quarters and the last 10 fiscal years of income statements, and the last 8 quarters and the last 5 fiscal years of cash flow statements and balance sheets.
2. **Handles the reporting periods and FMP's errors.**
   - **How often the company reports.** If its latest two periods end more than 120 days apart, it reports every six months, and its periods are half-years.
   - **A quarter that copies the year.** A quarterly cash flow statement identical to a fiscal year's is FMP filling the quarter with the year's figures. That quarter's cash flow figures show n/a.
   - **Out-of-date annual figures.** If FMP's latest fiscal year ends more than 15 months before the latest quarter, the annual figures are left out, with a note in the header.
   - **Figures FMP shows as zero.** A company that doesn't report a figure separately, such as stock pay or deferred revenue, gets a zero from FMP. It shows here as n/a.
   - **Shares outstanding.** The smaller of basic and diluted weighted-average shares. Diluted shares swing with profit and loss and with convertible debt, so the smaller figure gives the steadier trend.
3. **Writes one file per company.** It has a header with the currency, the latest period and any notes, then a legend defining every figure, then five sections. Each has an annual table (the last 5 fiscal years and the TTM) and, except the last, a quarterly table (the last 8 quarters):
   - **Sales and gross margin:** sales, growth and gross margin, plus gross margin over the last ten fiscal years and how far today's sits above its five-year low.
   - **Cash generation:** operating and free cash flow, each with its margin. The annual table adds stock pay, stock pay as a % of sales, and free cash flow minus stock pay.
   - **Investment:** capex and capex as a % of sales, D&A, capex divided by D&A, and acquisitions.
   - **Balance sheet and funding:** cash, short-term investments, total debt, net cash, deferred revenue, shares outstanding and share change, at each period's end, plus the cash received from issuing shares and spent on buybacks during each period.
   - **Debt and runway:** debt divided by operating cash flow, and cash runway. This section is annual only.
4. **Writes the read batches.** With no companies named, it writes `funding_read_batches.md`: every company in `high_growth_ai_companies.csv`, in industry order, in batches of 10 (`BATCH_SIZE` in the script).

##### API calls
- **FMP:**
  - `income-statement` (quarterly and annual): two calls per company.
  - `cash-flow-statement` (quarterly and annual): two calls per company.
  - `balance-sheet-statement` (quarterly and annual): two calls per company.

##### Known limitations
- FMP's standardized figures can be wrong or patchy, especially for foreign companies, and its annual and quarterly figures don't always agree. The legend says so, and the read is told to flag figures that don't fit.
- Capex leaves out equipment taken on finance leases, so it can understate investment.
- Acquisitions are cash paid at closing, so a deal paid in shares or with debt is missed.
- Stock pay can show as negative. That's usually an FMP error, but it can be genuine; the legend tells the read to compare it with the fiscal years.
- Debt divided by operating cash flow, and cash runway, assume the last four quarters continue, and runway leaves out undrawn credit lines.

##### Output
In `output/part4_funding_valuation/funding_sources/`:
- `{SYMBOL}_funding_sources.md`: one per company, the file the funding read reads.
- `funding_read_batches.md`: the read batches (see What it does).

It prints each company as written, or FAILED with the reason.

#### Valuation sources
##### What it's for
For each high growth AI company, gathers what the valuation read works from: the share price and how it has moved, the multiples investors pay today and over the last two years, and the sales, margins and earnings behind them, all from FMP. They go into one file per company.

##### How to run
```bash
python3 "AI Watchlist 2.0/valuation_sources.py"
```
- Run it after the **High growth AI companies** step. It reads `high_growth_ai_companies.csv`. Needs `FMP_API_KEY`.
- To refetch specific companies, name them: `python3 "AI Watchlist 2.0/valuation_sources.py" APH NVDA`. Named companies don't rewrite the batches file.
- **Prices move, so the valuation goes stale.** To refresh it, rerun this script, then the **Valuation read**, the **Funding and valuation judge batches**, the **Valuation judge** and the **Investable AI companies**.

##### What it does
1. **Fetches each company's figures from FMP.** It takes:
   - income statements, the last 12 quarters and the last 10 fiscal years;
   - balance sheets, the last 8 quarters;
   - daily closing prices, for the last four years;
   - the current quote;
   - an exchange rate, for companies that report in another currency.
2. **Handles the reporting periods and the currency.**
   - **How often the company reports.** If its latest two periods end more than 120 days apart, it reports every six months, and its periods are half-years.
   - **Out-of-date annual figures.** If FMP's latest fiscal year ends more than 15 months before the latest quarter, the gross margin history is left out, with a note in the header.
   - **Another reporting currency.** Sales, net income, debt and cash are converted to US dollars at today's exchange rate to work out the multiples, past quarters included.
3. **Works out the market cap.**
   - **For each quarter:** its closing price × the smaller of its basic and diluted weighted-average shares.
   - **For today:** today's price × the larger of FMP's current share count, from the quote, and the latest quarter's shares. The current count can miss a share class, and the quarter's average lags shares issued since.

   Enterprise value is the market cap plus debt, less cash and short-term investments.
4. **Writes one file per company.** It has a header with the currency, the latest period, the date of the price and any notes, then a legend defining every figure, then three sections:
   - **Quick reference:** today's price, its change over a month and a year, how far it is below its 52-week high, EV/sales and P/E, gross margin against its five-year low, and the share change over a year.
   - **Price and the business:** the last 8 quarters and today, with the share price and its change over a year, sales and their growth, gross margin, net income, EV/sales and P/E.
   - **Gross margin, last ten fiscal years.**
5. **Writes the read batches.** With no companies named, it writes `valuation_read_batches.md`: every company in `high_growth_ai_companies.csv`, in industry order, in batches of 10 (`BATCH_SIZE` in the script).

##### API calls
- **FMP:**
  - `income-statement` (quarterly and annual): two calls per company.
  - `balance-sheet-statement` (quarterly): one call per company.
  - `historical-price-eod/light`: one call per company.
  - `quote`: one call per company.
  - `quote-short`: up to two calls, for a company that reports in another currency.

##### Known limitations
- A quarter's share count is an average over the quarter, so it lags a large share issue. A quarter around a listing or a share-paid deal can show a market cap that's too low.
- Where some shares sit outside the listed class, as in an Up-C structure, past quarters' market caps are too low.
- FMP's share counts can be wrong for a quarter, which makes that quarter's multiples wrong.
- Past quarters' multiples use today's exchange rate, not the rate at the time.
- P/E uses reported net income, so one-off gains and charges move it.

##### Output
In `output/part4_funding_valuation/valuation_sources/`:
- `{SYMBOL}_valuation_sources.md`: one per company, the file the valuation read reads.
- `valuation_read_batches.md`: the read batches (see What it does).

It prints each company as written, or FAILED with the reason.

### Step 17: Funding and valuation reads

Two prompts, each writing one read for one judge. Neither needs the other, so they can run at the same time, and each can start as soon as its own sources are written.

#### Funding read
##### What it's for
For each high growth AI company, the model writes a factual account of whether the company can keep funding its own growth from the cash its business generates. It describes; it doesn't judge. The funding judge works from this read.

##### How to run
Give `Funding Read Prompt.md` to the model. It does the first batch in `funding_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Funding sources**.

##### What it does
1. Reads `funding_read_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_funding_sources.md` in full, then writes and saves its read before moving on. The read answers this question: *"Can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?"*

   It answers in three parts, each built on the one before:
   - **How much it reinvests, and whether its own cash pays for it:** whether operations generate cash, how much goes back into the business, whether that investment is for growth or maintenance, and how much of the cash depends on paying staff in stock.
   - **How dependable that cash is:** whether the cash flow is consistent, and whether it rests on margins or customer prepayments that may not last.
   - **What fills the gap, and whether it could hold up in a downturn:** how any shortfall is funded, with stock, debt or cash on hand, and whether the company could carry its debt, or how long its cash would last, if sales fell.
3. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)".

##### Known limitations
- The read works from FMP's figures alone. It doesn't see the company's contracts or growth prospects, so a company whose debt is backed by long contracts can read as riskier than it is.
- Where FMP's figures are inconsistent, the read says so and doesn't draw conclusions from them; those companies get thinner reads.
- It can miss acquisitions paid in shares or with debt, because the figures show only cash paid.

##### Output
In `output/part4_funding_valuation/funding_read/`:
- `{SYMBOL}_funding_read.md`: one per company, starting `# SYMBOL: Company Name`, then three sections:
  - How much it reinvests, and whether its own cash pays for it (up to 200 words);
  - How dependable that cash is (up to 200 words);
  - What fills the gap, and whether it could hold up in a downturn (up to 300 words).

The model's reply gives the batch number out of the total, the companies read, and the next batch.

#### Valuation read
##### What it's for
For each high growth AI company, the model writes a factual account of the gap between the company's price and its growth: against its current growth, and against its potential growth. It describes; it doesn't judge. The valuation judge works from this read.

##### How to run
Give `Valuation Read Prompt.md` to the model. It does the first batch in `valuation_read_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Valuation sources**.

##### What it does
1. Reads `valuation_read_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_valuation_sources.md`, current growth read and potential growth read in full, then writes and saves its read before moving on. The read answers this question: *"What is the gap between the company's price and its growth?"*

   It answers in three parts, the last two each built on the first:
   - **What the price reflects:** what investors pay for the company today, whether the multiples mislead, how the price has moved against sales, and what the price assumes about growth.
   - **The price against current growth:** which way the gap runs between what the price assumes and the growth the current growth read supports, and how wide it is.
   - **The price against potential growth:** the same, against the growth the potential growth read supports.

   The two gaps are separate: either growth read can support more growth than the other.
3. Marks the batch done.

Points from the model's own knowledge are labeled "(background knowledge)", and markings carried over from the growth reads are kept.

##### Known limitations
- The read is only as current as its price. The longer it sits after the **Valuation sources**, the further the price may have moved.
- The figures are older than the price. Where the price has moved a lot since the latest quarter, the read says so, and uses any later events the growth reads report to infer why, but it can't be sure.
- It works from the two growth reads, so their errors carry into it.
- Where FMP's figures are inconsistent, the read says so and doesn't draw conclusions from them.

##### Output
In `output/part4_funding_valuation/valuation_read/`:
- `{SYMBOL}_valuation_read.md`: one per company, starting `# SYMBOL: Company Name`, then three sections:
  - What the price reflects (up to 300 words);
  - The price against current growth (up to 200 words);
  - The price against potential growth (up to 200 words).

The model's reply gives the batch number out of the total, the companies read, and the next batch.

### Step 18: Funding and valuation judge batches

#### What it's for
Checks that every high growth AI company has a complete funding read and valuation read, then splits the companies into batches for the funding and valuation judges.

#### How to run
```bash
python3 "AI Watchlist 2.0/funding_valuation_judge_batches.py"
```
- Run it once every batch in `funding_read_batches.md` and `valuation_read_batches.md` is marked done. It reads `high_growth_ai_companies.csv` and both sets of reads.

#### What it does
1. Checks every company's two reads (see Checks).
2. Writes the judge batches: every high growth AI company, in industry order, in batches of 30 (`BATCH_SIZE` in the script). It writes the same batches into one file for each judge. Each batch is one judge session.
3. Writes every read of each kind into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if either of a company's reads:
- is missing;
- doesn't start with `# SYMBOL:`;
- doesn't have its three sections in order;
- has a section with no text.

#### API calls
None.

#### Known limitations
- It checks each read's form, not its quality.
- It can't tell a read from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.
- It checks both reads every time, so refreshing valuation alone also rewrites the funding judge batches. They come out the same, but any done marks in that file are cleared.

#### Output
In `output/part4_funding_valuation/funding_valuation_judge_batches/`:
- `funding_judge_batches.md` and `valuation_judge_batches.md`: the judge batches (see What it does).
- `funding_reads_all.md` and `valuation_reads_all.md`: every read of each kind, in industry order. For reference only; no later step uses them.

It prints the number of companies checked and the number of batches.

### Step 19: Funding and valuation judges

Two prompts, each judging one read. Neither needs the other, so they can run at the same time.

#### Funding judge

##### What it's for
For each high growth AI company, the model answers the funding read's question from that read.

##### How to run
Give `Funding Judge Prompt.md` to the model. It does the first batch in `funding_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Funding and valuation judge batches** step.

##### What it does
1. Reads `funding_judge_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_funding_read.md` in full, then decides and saves its judgment before moving on. It answers *"Can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?"* with one of four answers:
   - `yes, even in a downturn`: the cash its business generates pays for its growth, and would still pay for it in a downturn.
   - `yes, only in good times`: that cash pays for its growth now, but a downturn could strain it.
   - `no, but funded`: that cash doesn't yet pay for its growth, but the company has years of cash in hand, or steady access to money, to keep funding it.
   - `no`: that cash doesn't pay for its growth, and the company depends on raising new money soon.
3. Marks the batch done.

It judges from the read alone.

##### Known limitations
- It judges from the read only, so it inherits any gaps in the read.
- Neighboring answers can be close calls, especially `yes, even in a downturn` and `yes, only in good times`, and the answer can differ between runs.
- Each batch holds up to 30 companies from the same industries, so the judge could compare them with each other, or judge the later ones less carefully. The prompt warns against both.

##### Output
In `output/part4_funding_valuation/funding_judge/`:
- `{SYMBOL}_funding_judge.md`: one per company, starting `# SYMBOL: Company Name`, then two lines:
  - `Decision:` one of the four answers;
  - `Reason:` three to five sentences explaining the decision.

The model's reply gives the batch number out of the total, the number judged, how many got each answer, and the next batch.

#### Valuation judge

##### What it's for
For each high growth AI company, the model answers the valuation read's question from that read, twice: against current growth and against potential growth.

##### How to run
Give `Valuation Judge Prompt.md` to the model. It does the first batch in `valuation_judge_batches.md` not marked done, then marks it done.
- Repeat, one session per batch, until every batch is marked done.
- To run batches in parallel, give each session its own batch number, for example "Do batch 3." Sessions left to choose would all pick the same first unmarked batch.
- Run it after the **Funding and valuation judge batches** step.

##### What it does
1. Reads `valuation_judge_batches.md` to find its batch.
2. For each company in the batch, in order: reads its `{SYMBOL}_valuation_read.md` in full, then decides and saves its judgment before moving on. It answers *"What is the gap between the company's price and its growth?"* twice, against current growth and against potential growth. Each answer says how much growth the price assumes against the growth that read supports:
   - `well below`: far less growth than the read supports.
   - `below`: somewhat less.
   - `in line`: roughly the same.
   - `above`: somewhat more.
   - `well above`: far more.

   The two answers are independent, so the price can sit below one and in line with or above the other.
3. Marks the batch done.

It judges from the read alone. Where the read's own evidence clearly points to a different answer from the one the read states, it gives that answer and says why.

##### Known limitations
- It judges from the read only, so it inherits any gaps in the read.
- Neighboring answers can be close calls, and the answer can differ between runs.
- The answers are only as current as the price in the **Valuation sources**.
- Each batch holds up to 30 companies from the same industries, so the judge could compare them with each other, or judge the later ones less carefully. The prompt warns against both.

##### Output
In `output/part4_funding_valuation/valuation_judge/`:
- `{SYMBOL}_valuation_judge.md`: one per company, starting `# SYMBOL: Company Name`, then four lines:
  - `Current growth:` one of the five answers;
  - `Current growth reason:` three to five sentences explaining it;
  - `Potential growth:` one of the five answers;
  - `Potential growth reason:` three to five sentences explaining it.

The model's reply gives the batch number out of the total, the number judged, how many got each answer for current growth and for potential growth, and the next batch.

### Step 20: Investable AI companies

#### What it's for
Checks every judgment from the funding and valuation judges and writes the investable AI companies: every high growth AI company that doesn't depend on raising new money, and whose price is in line with or below at least one view of its growth, with all its answers.

#### How to run
```bash
python3 "AI Watchlist 2.0/investable_ai_companies.py"
```
- Run it once every batch in `funding_judge_batches.md` and `valuation_judge_batches.md` is marked done. It reads `high_growth_ai_companies.csv`, both sets of judge files, and the **Valuation sources** files.

#### What it does
1. Checks every company's two judge files and its valuation sources file (see Checks).
2. Writes every company with the growth answers from `high_growth_ai_companies.csv`, the funding answer, both valuation answers, and the date of the price the valuation used, for reference.
3. Writes the kept companies: those whose funding answer isn't `no` (`DROP_FUNDING` in the script), and whose two valuation answers aren't both `above` or `well above` (`DROP_VALUATION`).
4. Writes every judgment of each kind into one file, for reference.

#### Checks
It stops, listing every problem, and writes nothing if:
- either of a company's judge files is missing or doesn't start with `# SYMBOL:`;
- the funding judge file has a Decision or Reason line missing or empty, or a Decision other than the four answers;
- the valuation judge file has any of its four lines missing or empty, or a Current growth or Potential growth answer other than the five answers;
- the company's valuation sources file is missing or has no "Price as of" date.

#### API calls
None.

#### Known limitations
- It checks each judgment's form, not its quality.
- It can't tell a judgment from an earlier run from a new one, so a full rerun must start with an empty `output/` folder.
- A reason written on the line below its label rather than on the same line is reported as empty, and the run stops.
- The price date comes from the **Valuation sources** file, not the read. If the sources are refetched without rerunning the **Valuation read** and **Valuation judge**, the date is newer than the price the answers used.
- The cut trusts each judge's answer. A narrow gap can be answered `in line` in one run and `above` in another, so a company near the line may be kept in one run and not in the next.

#### Output
- `investable_ai_companies.csv`, at the top of `output/`: one row per kept company, in industry order, with these columns:
  - `symbol`, `company_name`, `industry`, `subsectors`, `current_growth`, `potential_growth`: from `high_growth_ai_companies.csv`;
  - `funding`: the funding judge's answer;
  - `valuation_current` and `valuation_potential`: the valuation judge's two answers;
  - `price_date`: the date of the price the valuation used, as `YYYY-MM-DD`.
- `funding_valuation_judged_all.csv`, in `output/part4_funding_valuation/investable_ai_companies/`: every high growth AI company, with the same columns. For reference only.
- `funding_judged_all.md` and `valuation_judged_all.md`, in the same folder: every company's judge file for each judge, in industry order. For reference only.

It prints the number judged and the number kept, and for each of the three new columns, how many got each answer.

## Part 5: Priority

*To be written.*

### Step 21: Deal sources

#### What it's for
For each investable AI company, finds the SEC filings that announce or complete a deal, and the two figures the deals rule needs: the company's value and its latest quarter end. Each company with deal filings gets its own file, and every company goes in one summary.

#### How to run
```bash
python3 "AI Watchlist 2.0/deal_sources.py"
```
- Run it after the **Investable AI companies** step, on the day the check should hold. It reads `investable_ai_companies.csv`. Needs `FMP_API_KEY`.
- To refetch specific companies, name them: `python3 "AI Watchlist 2.0/deal_sources.py" MRVL TT`. Named companies don't rewrite the summary.

#### What it does
1. **Gets each company's value and latest quarter end from FMP.** The value is today's price × the larger of FMP's current share count and the latest quarter's shares (the smaller of basic and diluted), as in the **Valuation sources**. If the two share counts differ by more than 20%, it notes that the value may be wrong.
2. **Lists the company's SEC filings from the last 18 months** (`LOOKBACK_DAYS` in the script). A company with none is marked as having no SEC filings.
3. **Flags three kinds of filing:**
   - **Deal forms:** merger proxies, tender offer filings, 425s, S-4s and F-4s, with who filed each and which company it is about.
   - **8-Ks reporting item 1.01 (a material agreement) or 2.01 (a completed purchase or sale):** it searches the first 4,000 characters of that item's section for merger or purchase-agreement wording.
   - **6-Ks, the reports foreign companies file:** it searches the filing for deal wording.

   For each 8-K or 6-K with a match, it keeps up to two passages, with 500 characters on either side of the wording.
4. **Writes a file for each flagged company, and the summary for every company.** A company is to read if it was flagged or has no SEC filings.

#### API calls
- **FMP:**
  - `income-statement` (quarterly, the latest quarter): one call per company.
  - `quote`: one call per company.
- **SEC EDGAR:**
  - `sec.gov/files/company_tickers.json`: ticker to SEC ID.
  - `data.sec.gov/submissions/CIK{id}.json`: the filing list.
  - `sec.gov/Archives/edgar/data/...`: each 8-K reporting item 1.01 or 2.01, each 6-K, and the headers of the deal forms.

#### Known limitations
- It finds deals only in filings. A deal reported only under another 8-K item, such as 7.01 or 8.01, or only in the news, is missed. Large deals usually have deal forms, or are reported under item 1.01 or 2.01.
- Most flags are false alarms: loans, note indentures, warrants and buybacks use the same wording as deals. The **Deal facts** step clears them.
- The value uses today's price, so it moves every day. A deal near a third of the company's value can pass one day and fail the next.
- Companies with no SEC filings, such as some foreign companies traded over the counter, are checked by the **Deal facts** step's web search instead.

#### Output
In `output/part5_priority/deal_sources/`:
- `{SYMBOL}_deal_sources.md`: one per flagged company, the file the **Deal facts** step reads.
- `deal_sources_summary.csv`: one row per company, with these columns:
  - `symbol`, `company_name`, `industry`: from `investable_ai_companies.csv`;
  - `to_read`: `yes` if the **Deal facts** step reads it;
  - `sec_filings`: `no` if SEC lists no filings for it in the last 18 months;
  - `flagged`, `deal_forms`, `filings_with_deal_language`, `download_failures`: what was found;
  - `value_usd`, `price_date`, `latest_quarter_end`, `value_note`: the figures the deals rule uses.

It prints each company's result, then the number checked, flagged, with no SEC filings, and to read.

### Step 22: Deal facts

#### What it's for
For each company to read, the model records the facts of every merger, acquisition, sale or spin-off it has agreed. It records facts only; the **Deal check** step applies the rule.

#### How to run
Give `Deal Facts Prompt.md` to the model. One session does every company.
- If the session stops before the end, start another. It carries on from the first company without a row.
- Run it after the **Deal sources** step.

#### What it does
1. Reads `deal_sources_summary.csv` to find the companies to read, and `deal_facts.md`, if it exists, to skip those already done.
2. For each company, in order: reads its `{SYMBOL}_deal_sources.md` in full, or, if it has no SEC filings, searches the web for deals in the last 18 months. Then it records and saves its deals before moving on. It answers this question: *"What mergers, acquisitions, sales or spin-offs has the company agreed?"*
   - **A deal** is a signed, definitive agreement in which the company is acquired or merged, or buys, merges in, sells or spins off a business. Rumours, talks, non-binding offers, bids its board hasn't recommended, buybacks, loans, commercial agreements and minority stakes aren't deals.
   - **Where the file doesn't give a deal's value or its current status,** it opens the filing links, then searches the web.

#### Known limitations
- It sees only the deals its sources show: the company's file and the filings it links to, or the web for companies with no SEC filings.
- Some deals have no announced value, and some closings give only a month. The prompt says how to fill these in, and the Note says so, but the figures can be estimates.
- The model can misread a role or a status. The prompt lists the common mistakes.

#### Output
In `output/part5_priority/deal_facts/`:
- `deal_facts.md`: one table, one row per deal, and one `none` row for a company with no deal. Its columns:
  - `Symbol`;
  - `Role`: `being acquired or merged`, `buying or merging`, `selling or spinning off`, or `none`;
  - `Counterparty`: the other company, or the business bought or sold;
  - `Status`: `pending`, `completed` or `called off`;
  - `Signed` and `Completed`: dates, as `YYYY-MM-DD`;
  - `Deal value ($M)`: the value announced at signing, or else the market value of the business, in millions of US dollars;
  - `Value source`: the filing or article the value comes from;
  - `Note`: anything that affects the deal's facts, or, for `none`, what the flagged filings were instead.

The model's reply gives the number of companies read, the number of deals by role and status, and any company whose facts it couldn't confirm.

### Step 23: Deal check

#### What it's for
Checks the deal facts, applies the deals rule, and writes the record of which companies are set aside and why.

#### How to run
```bash
python3 "AI Watchlist 2.0/deal_check.py"
```
- Run it after the **Deal facts** step. It reads `investable_ai_companies.csv`, `deal_sources_summary.csv` and `deal_facts.md`.

#### What it does
1. Checks the facts (see Checks).
2. For each company the **Deal facts** step read, applies the deals rule. A company is set aside if, on the run date:
   - it is being acquired or merged, and the deal is pending or has completed;
   - its pending deals total at least a third of its own value (`SHARE` in the script); or
   - its deals completed after its latest quarter end total at least a third of its own value.

   The pending deals and those completed after the quarter end are added together. Deals completed on or before the latest quarter end are already in the company's results, and deals called off are ignored.
3. A company with a counted deal that has no value, or with no value of its own, can't be size-tested. It is kept, with a warning.
4. Writes the record.

#### Checks
It stops, listing every problem, and writes nothing if:
- a company in `investable_ai_companies.csv` isn't in `deal_sources_summary.csv`;
- the table in `deal_facts.md` doesn't have the nine columns;
- a company marked to read has no row, or a company not marked to read has rows;
- a Role or Status isn't one of the allowed answers;
- a Signed or Completed date isn't a `YYYY-MM-DD` date;
- a completed deal has no Completed date;
- a deal value isn't a number.

#### API calls
None.

#### Known limitations
- It checks the facts' form, not their accuracy.
- A company with a counted deal of unknown value is kept, even if its other deals come close to a third. The warning names it, so check it by hand.
- The value and the latest quarter end come from the summary. If the **Deal sources** step is rerun, rerun the **Deal facts** step too, or the facts may not match the filings.
- It can't tell facts from an earlier run from new ones, so a full rerun must start with an empty `output/` folder.

#### Output
In `output/part5_priority/deal_check/`:
- `deal_check.csv`: one row per company the **Deal facts** step read, with these columns:
  - `symbol`, `company_name`;
  - `outcome`: `kept` or `set aside`;
  - `rule`: the rule that set it aside: `being acquired or merged`, `large deal pending`, or `large deal completed after the latest quarter`;
  - `deals_counted`: the deals the size test counted;
  - `deal_total_musd`, `company_value_musd`, `share_of_value`: the size test, in millions of US dollars;
  - `latest_quarter_end`;
  - `reason`: one sentence.

It prints the number checked, kept and set aside, with each set-aside company's rule, then any warnings.
