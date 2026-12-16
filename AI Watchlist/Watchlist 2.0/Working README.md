# Watchlist 2.0

The steps run in this order: Descriptions, Staging, Description pass, Combine candidates, AI Role, AI Role read, Collect, AI Role judge, Combine AI Role. Every script writes to `output/`, next to the scripts, unless given `--out DIR`.

## Descriptions

`descriptions.py` builds the list of companies the later steps work from.

### How to run

```bash
descriptions.py
```

- Takes about 12 minutes.
- Needs the `FMP_API_KEY` environment variable.

### Filters

A company is kept if it passes all of these:
- Active common stock on NASDAQ, NYSE, AMEX, OTC or PNK (no ETFs or funds).
- Not in an excluded industry: banks, insurance, asset management and other financials; REITs and real estate; precious metals; biotechnology.
- Market cap of at least $1B.
- Daily dollar volume of at least $1M.
- Prior-year sales of at least $10M, in US dollars.
- Sales growth of at least 10%, either over the trailing year or in the latest quarter year over year.

Known limitations:
- Companies that report every six months get growth measured over the wrong periods.
- Companies with fewer than 8 quarters of history are dropped.

### Output

`descriptions.csv`: symbol, company name, industry and description, one row per company.

## Staging

`staging.py` gathers, for each of the 12 sub-sectors, every company in `descriptions.csv` that might belong to it.

### How to run

```bash
staging.py
```

- Reads `descriptions.csv` from the output folder.
- Makes no API calls.

### How a company is staged

For each sub-sector, a company is staged if either:
- its industry is one of the sub-sector's industries; or
- its description matches one of the sub-sector's searches. A paired term counts only if its context word also appears in the same description.

Staging only gathers. It does not judge whether a company belongs.

### Output

- `staged_{subsector}.md`, one per sub-sector: one entry per company, grouped by industry. Each entry is a tag, `[SYMBOL | Company Name | Industry | matches]`, followed by the company's description. A company staged for its industry alone is tagged `no match`.
- `staged.csv`: one row per staged company, with its columns from `descriptions.csv`, the sub-sectors it was staged in, and why for each.
- It prints the number of companies staged in each sub-sector and in total.

## Description pass

`Description Pass Prompt.md` judges the staged companies, one sub-sector per run.

### How to run

Give the prompt to the model with one sub-sector, such as `networking`. It reads that sub-sector's section of `AI Sub-Sectors.md` and `staged_{subsector}.md`.

### The question

For each company: is it positioned to meaningfully benefit from the growth of the sub-sector, based on the products and services it offers or could reasonably offer?

### Output

`picks_{subsector}.md`: one line per company kept, as `SYMBOL:reason`.

## Combine candidates

`combine_candidates.py` puts every company kept in the description pass into one file.

### How to run

```bash
combine_candidates.py
```

- Reads `staged.csv` and all 12 `picks_{subsector}.md` files from the output folder.
- Makes no API calls.

### Checks

It stops, listing every problem, and writes nothing if:
- any of the 12 picks files is missing;
- a line is not `SYMBOL:reason`;
- a symbol was not staged for that sub-sector;
- a symbol appears twice in one file.

### Output

- `candidates.csv`: one row per kept company, with symbol, company name, industry, description, and the sub-sectors that kept it. The reasons stay in the `picks_{subsector}.md` files.
- It prints the number of candidates and the number kept in each sub-sector.

## AI Role

Builds one file per company with what its SEC filings, its revenue figures and recent news say about its AI role.

### How to run

```bash
ai_role_gather.py MU=memory GOOG=data,processors,runtime,tools
```

- Each company is written as `SYMBOL=sub-sectors`, with the sub-sectors separated by commas.
- Or add `--candidates` to run every company in `candidates.csv`, or `--candidates power` (or several, comma-separated, such as `--candidates data,trust,runtime,tools`) to run only the companies with at least one of those sub-sectors.
- `ai_role_gather.py` runs the three scripts below, then combines their outputs.
- Add `--combine-only` to only rebuild the combined files from outputs already saved.
- Add `--out DIR` to write somewhere else.
- The revenue and news scripts, and a full gather run, need the `FMP_API_KEY` environment variable.

### Output

`{SYMBOL}_ai_role_sources.md`, in this order:
1. **Header:** symbol, company name (from `candidates.csv`, when the company is there), and "No SEC filings" if the company has none.
2. **Description**, from `candidates.csv`.
3. **Revenue breakdown**, from `ai_role_revenue.py`.
4. **Filing passages**, from `ai_role_filings.py`.
5. **News**, from `ai_role_news.py`.

Each script also saves its own section as `{SYMBOL}_revenue.md`, `{SYMBOL}_filings.md` or `{SYMBOL}_news.md`.

With `--candidates`, it also writes `ai_role_batches.md`: every candidate, in industry order, in batches of 15 (`BATCH_SIZE` in `ai_role_gather.py`). Each batch is one AI Role read session.

While the AI Role read batches are under way, refetch specific companies with the typed form (`ai_role_gather.py ANET=networking`). Running with `--candidates` rewrites `ai_role_batches.md` and clears the done marks.

### Filings fetch (used by the filings and revenue scripts)

- **Source:** SEC EDGAR.
  - `sec.gov/files/company_tickers.json` maps the ticker to the company's SEC ID.
  - `data.sec.gov/submissions/CIK{id}.json` gives the list of its filings.
  - `sec.gov/Archives/edgar/data/...` is where each filing is downloaded.
- **What it takes:** both the latest annual report (10-K, 20-F or 40-F) and the latest 10-Q, when they exist. If only one exists, it takes that one. Foreign filers don't file 10-Qs, so they get the annual report only.
- **Filings older than two years are ignored.**
- **If there are none,** the company is flagged "No SEC filings".

### `ai_role_filings.py`: filing passages

- **Usage:** `ai_role_filings.py SYMBOL=sub-sectors ...`
- **Searches** each filing for AI-related terms:
  - The AI search (AI, artificial intelligence, machine learning, large language models, foundation models, superintelligence) runs for every company.
  - A physical sub-sector (processors, racks, memory, wafers, networking, cooling, power, electrical) runs its own search.
  - Any digital sub-sector (runtime, trust, tools, data) runs all five digital searches: Models and Inference, Runtime, Trust, Tools, Data.
- **Broad terms are gated.** For example, "DRAM" or "servers" only count if an AI or data center term appears within about two sentences.
- **Each match** keeps about 125 characters on either side, widened to whole sentences. Overlapping matches are merged.
- **Passages** are listed by filing, in document order. Each starts with a tag: `[10-K, period ended 2026-09-03 | Memory | hbm; dram]` (form and period, the searches that found it, the matched terms).

### `ai_role_revenue.py`: revenue breakdown

- **Usage:** `ai_role_revenue.py SYMBOL ...`
- **From the filings:** reads the revenue figures tagged in each filing (inline XBRL), broken down by segment, product and market.
  - It covers every period the filing tags: years from the annual report; the quarter and year-to-date from the 10-Q.
  - Each figure shows revenue in millions, its % of the company total, and growth against the same period a year earlier, both taken from the same filing.
- **From FMP** (`/stable/revenue-product-segmentation`): the annual product breakdown for the last 3 years, as a check on the filing figures.
  - It shows values only.
  - It's skipped if FMP's data is more than about a year older than the filing's annual report.

### `ai_role_news.py`: news

- **Usage:** `ai_role_news.py SYMBOL ...`
- **Source:** FMP (`/stable/news/stock`), the last 13 weeks, one request per week.
- **What FMP gives** for each article: title, source, URL, date and a short excerpt, not the full article.
- **Filter:** an article is kept if its title or excerpt mentions an AI term or the name of a major AI lab, hyperscaler or chip maker. A company's own name doesn't count for its own news.
- **Kept:** up to 4 articles per week, newest first, at most 52 in total.

## AI Role read

`AI Role Read Prompt.md` writes each company's AI Role read, one batch of `ai_role_batches.md` per session.

### How to run

Give the prompt to the model. It does the first batch not marked done, or the batch number it is given, then marks that batch done. It reads `AI Sub-Sectors.md` and each company's `{SYMBOL}_ai_role_sources.md`.

- Repeat it, one session at a time, until every batch in `ai_role_batches.md` is marked done.
- To run batches in parallel, for example with agents, give each session its own batch number; sessions left to choose would all pick the same first unmarked batch.

### The question

For each company: what does it do today, and what is it well positioned to do, across the AI sub-sectors?

### Output

`ai_role_reads/{SYMBOL}_ai_role_read.md`, one per company, with three sections: What it does in AI today (up to 300 words), Its other businesses (up to 150), and What it is well positioned to do in AI (up to 150).

## Collect

`ai_role_collect.py` checks the AI Role reads and lists them for the judge.

### How to run

```bash
ai_role_collect.py
```

- Run it once every batch in `ai_role_batches.md` is marked done.
- Reads `candidates.csv` and `ai_role_reads/` from the output folder. Makes no API calls.

### Checks

It stops, listing every problem, and writes nothing if any candidate's read is missing, doesn't start with `# SYMBOL:`, doesn't have the three sections in order, or has a section with no text.

### Output

- `ai_role_reads.md`: every read, in industry order. For reference only; the workflow doesn't use it.
- `ai_role_judge_batches.md`: the companies in batches of 30 (`JUDGE_BATCH_SIZE`), in the same order. Each batch is one judge session.

## AI Role judge

`AI Role Judge Prompt.md` decides, for each company, its sub-sectors and whether to keep it, one batch of `ai_role_judge_batches.md` per session.

### How to run

Give the prompt to the model. It does the first batch not marked done, or the batch number it is given, then marks that batch done. It reads `AI Sub-Sectors.md` and each company's `ai_role_reads/{SYMBOL}_ai_role_read.md`, and judges in groups of 10.

- Repeat it, one session at a time, until every batch in `ai_role_judge_batches.md` is marked done.
- To run batches in parallel, give each session its own batch number.

### The question

Does the company belong on a watchlist of AI companies? Based on its AI Role read: does it have a meaningful role in the AI sub-sectors today, or a credible path to meaningfully benefit from their growth, and in which sub-sectors?

### Output

`ai_role_judge/{SYMBOL}_ai_role_judge.md`, one per company: Sub-sectors, Decision (keep or drop) and Reason (two to four sentences). The reasons are kept for review and training; later steps do not use them.

## Combine AI Role

`ai_role_combine.py` puts every company kept by the AI Role judge into one file.

### How to run

```bash
ai_role_combine.py
```

- Run it once every batch in `ai_role_judge_batches.md` is marked done.
- Reads `candidates.csv` and `ai_role_judge/` from the output folder. Makes no API calls.

### Checks

It stops, listing every problem, and writes nothing if any candidate's judge file is missing, doesn't start with `# SYMBOL:`, has a Sub-sectors, Decision or Reason line missing or empty, has a Decision other than keep or drop, or names a sub-sector that isn't one of the 12.

### Output

- `ai_role_kept.csv`: one row per kept company, with the columns of `candidates.csv`. The sub-sectors column holds the judge's sub-sectors (empty for a kept company with none) in place of the description pass's.
- `ai_role_judged.md`: every company's judgment, in industry order. For reference only.
- It prints the number judged, kept and dropped, and how many were kept with no sub-sector.
