# AI Watchlist 2.0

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
`ai_market_screen.csv`, at the top of `output/`: symbol, company name, industry and description. It prints the count left after each filter.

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
- `ai_keyword_match_all.csv`: every matched company, with its columns from `ai_market_screen.csv`, the sub-sectors it matched, and why for each. Step 4 uses it to check the picks.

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
3. Answers this question for each company, verbatim from the prompt: *"is it positioned to meaningfully benefit from the growth of the `{SUBSECTOR}` sub-sector, based on the products and services it offers or could reasonably offer? Meaningful means the benefit could become a major driver of the company's growth."*
4. Writes the companies it keeps to its picks file (see Output), each with a one- or two-sentence reason. Points from the model's own knowledge are labeled "(background knowledge)".

#### Known limitations
- It judges from FMP's description plus the model's own knowledge, which can be out of date or miss a business.
- A long list, such as networking's 277 companies, is judged in one session, and later companies can get less care.

#### Output
In `output/part1_potential_ai_companies/3_description_pass/`:
- `ai_description_picks_{subsector}.md`: one file per sub-sector, one line per kept company, as `SYMBOL:reason`, in the order of the keyword-match list.

The model's reply gives the number of companies read and kept.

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
`potential_ai_companies.csv`, at the top of `output/`: symbol, company name, industry, description, and the sub-sectors that kept it, separated by ", ". The reasons stay in the picks files.

It prints the number of potential AI companies and the number kept in each sub-sector.
