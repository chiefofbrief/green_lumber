# Current Growth Read Prompt

**Current growth read** asks one question about each company: is AI driving substantial sales growth at the company now or in the near term, and can that growth last?

The read answers it in four parts: how fast the company's sales are growing now, what growth is coming in the near term, how much of that growth comes from AI, and whether the growth can last.

You describe each company; you do not judge it. Later steps build on your read, so it must be accurate and grounded in the evidence.

## Inputs
- **`current_growth_read_batches.md`:** the companies to read, one line per batch of up to 30, e.g. `Batch 7: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_current_growth_sources.md`:** one file per company, holding:
  - **Description:** what the company does, in its own profile. Use it as context for the figures; it can be out of date or leave out newer businesses.
  - **The figures,** in three sections:
    - sales growth, its acceleration and gross margin, by quarter and by fiscal year;
    - acquisition spending, by quarter and by fiscal year, and the revenue breakdown by segment, product or market from the company's filings. The breakdown can be incomplete, and its periods can differ from the other figures;
    - free cash flow, net cash and shares outstanding, by quarter and by fiscal year.
  - **Legend:** how every figure is calculated. Use it whenever a figure's meaning is not obvious.
  - [INPUTS TO DECIDE: investment figures (capex, D&A, R&D) and filing passages (contracted demand, AI investments, customer concentration, and possibly guidance), moved here from step 12.]

  A company that reports every six months is flagged at the top of its file; its periods are half-years.
- [INPUTS TO DECIDE: `{SYMBOL}_ai_role_read.md`, the AI role read.]

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `current_growth_read_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part3_growth/10_current_growth_sources/current_growth_read_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read and write each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_current_growth_sources.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/10_current_growth_sources/{SYMBOL}_current_growth_sources.md" <chunk number> <<'PY'`
   [INPUTS TO DECIDE: a step reading `{SYMBOL}_ai_role_read.md`, with its path.]
2. Write **How fast sales are growing**, **Growth coming in the near term**, **How much of the growth is AI** and **Whether the growth can last**, as defined in the **Output** section.
3. Save the read with the Write tool at `AI Watchlist 2.0/output/part3_growth/11_current_growth_read/{SYMBOL}_current_growth_read.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `current_growth_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
The read answers the question ***Is AI driving substantial sales growth at the company now or in the near term, and can that growth last?*** in four sections: how fast the company's sales are growing now, what growth is coming in the near term, how much of that growth comes from AI, and whether the growth can last. Each section's guidance below lists what to keep in mind, not everything to cover.

- **Each read file,** with the heading copied from the first line of the sources file:
  ```
  # SYMBOL: Company Name

  ## How fast sales are growing

  ## Growth coming in the near term

  ## How much of the growth is AI

  ## Whether the growth can last
  ```
- **How fast sales are growing** (one or two paragraphs, up to 300 words): how fast the company's sales are growing today, and what is driving that growth.
  - **The growth itself:**
    - how fast sales are growing, from both the annual and the quarterly figures;
    - whether growth is speeding up or slowing down;
    - which segments, products or markets account for the growth, where the revenue breakdown shows it.
  - **Context for that growth:**
    - how today's growth compares over time and with the company's own history: how volatile growth has been, how it compares with the last five years, and whether part of it comes from an easy comparison with a weak period a year earlier;
    - how much of the growth is organic, judged from the acquisition spending and the timing of jumps in sales.
- **Growth coming in the near term** (one or two paragraphs, up to 200 words): what sales growth is already lined up for the next year or two, beyond what shows in sales today.
  - **Commitments:**
    - **Committed demand:** where the filing passages give backlog, remaining performance obligations, multiyear agreements or customer deposits, say how much it is relative to sales.
    - **Investment:** the investment figures and the filing passages on investment show whether the company is building the capacity or products to capture the growth ahead.
  - **Other signals:**
    - **Demand ahead of supply:** signs that customers want more than the company can deliver, such as products sold out, on allocation or in short supply.
    - **The company's expectations:** guidance or targets the company has given for the next year or two.
- **How much of the growth is AI** (one or two paragraphs, up to 200 words): how much of the company's growth today and in the near term comes from AI. AI drives growth in two ways:
  - **Supplying AI:** growth from selling the hardware, infrastructure, software or services that others use to build and run AI.
  - **Using AI in its own business:** growth from using AI to sell more of what the company already sells. This is seldom reported, so it is an inference; say what evidence supports it.
- **Whether the growth can last** (one or two paragraphs, up to 200 words): whether anything supporting the company's growth, today and in the near term, may not last.
  - **Prices:** whether gross margin rising with sales suggests that part of the growth comes from higher prices rather than more volume.
  - **Funding:** whether the company's own cash (free cash flow) pays for its growth and acquisitions, or whether falling net cash, rising net debt or a rising share count shows that debt or new shares fill the gap.
  - **Customers:** how much of the growth depends on a few customers, where the filing passages show them accounting for a large share of sales.
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Reading a change in growth without its level.** Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- **Judging acceleration by whether growth is fast or rising.** Acceleration is the change in growth, not growth itself. Read it from the actual sequence of periods: +5pp, then +19pp, then +7pp is speeding up each time, but the speed-up peaked in the second period.
- **Leaving out acquired growth.** Acquired revenue is still growth. Say how much of the growth was acquired, but do not leave it out.
- **Missing acquisitions not paid in cash.** The acquisition figures show only the cash paid at closing, so a deal paid any other way, such as in shares, by taking on debt or with later payments, can be missed. A jump in sales with no matching acquisition spending may be one; a jump in the share count at the same time points to a deal paid in shares.
- **Treating the revenue breakdown as the whole business.** Where it is incomplete, say what share of sales it covers, and do not treat the rest as zero.
- **Building on figures that don't fit together.** The figures come from FMP, and some are missing (n/a) or inconsistent. FMP's annual and quarterly figures, such as capex, D&A and R&D, do not always agree: small gaps are normal, but a sharp gap means one of the figures is wrong. Say so, and do not draw conclusions from them.
- **Treating missing passages as evidence against.** The searches find only the terms they list, and a company without SEC filings has no passages at all. Missing passages are missing information, not a sign that the company has no committed demand or investment.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the input files and what you know about the company. Label any point from your own knowledge "(background knowledge)". Where an input read marks a point as background knowledge, keep the marking when you use it.
- Cite the evidence behind each statement, such as figures, customers, contracts and dates, in whatever form reads best. Choose the evidence that proves the point, not every figure available.
- Inferences are fine if they are supported by the inputs and worded as inferences. Numbers worked out from the inputs are fine if you say how you got them.
- Write in complete sentences, without a summary rating or label.
- Use only the files this prompt names. Do not look anything up.
- Never alter the input files. Write only the read files and the done mark in `current_growth_read_batches.md`.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Current Growth Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Run every command from the repository root.

## Reader Script
```bash
python3 - "<path>" <chunk number> <<'PY'
import sys

path, n = sys.argv[1], int(sys.argv[2])
LIMIT = 20000
lines = open(path, encoding="utf-8", errors="ignore").read().split("\n")
chunks, cur, size = [], [], 0
for i, line in enumerate(lines, 1):
    s = f"{i}: {line}"
    if cur and size + len(s) + 1 > LIMIT:
        chunks.append(cur)
        cur, size = [], 0
    cur.append(s)
    size += len(s) + 1
if cur:
    chunks.append(cur)
total = len(chunks)
if n < 1 or n > total:
    print(f"No chunk {n}. This file has {total} chunks.")
    sys.exit()
print(f"=== chunk {n} of {total} ===")
print("\n".join(chunks[n - 1]))
if n == total:
    print("=== end of file ===")
PY
```
