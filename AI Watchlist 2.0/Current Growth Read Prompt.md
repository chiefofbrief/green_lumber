# Current Growth Read Prompt

**Current growth read** asks one question about each company: how are the company's sales growing now?

The read answers it in three parts: the sales trajectory (how fast sales are growing, whether that is speeding up or slowing down, how steady it is, and how it compares with the company's own history); what is driving it (which businesses, acquisitions, and possibly higher prices); and how the growth is financed (the company's own cash, debt or new shares).

You describe each company; you do not judge it. The next step judges how much each company could grow from your read, without the figures, so the read must be accurate and grounded in the figures.

## Inputs
- **`current_growth_read_batches.md`:** the companies to read, one line per batch of up to 30, e.g. `Batch 7: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_current_growth_sources.md`:** one file per company, holding:
  - **Header:** the reporting currency, sales over the last four quarters (TTM), market cap and the latest period. A company that reports every six months is flagged; its periods are half-years.
  - **Description:** what the company does, in its own profile. Use it as context for the figures; it can be out of date or leave out newer businesses.
  - **Legend:** how every figure in the file is calculated. Use it whenever a figure's meaning is not obvious.
  - **1. Sales and gross margin:** trailing-year growth with its acceleration, quarterly growth with its acceleration and gross margin, and five fiscal years plus TTM of sales, growth and gross margin.
  - **2. What's driving it:** acquisition spending for the same years, and the revenue breakdown by segment, product or market from the company's filings. The breakdown can be incomplete, and its periods can differ from the quarterly figures.
  - **3. How growth is financed:** free cash flow, net cash and shares outstanding for the same years.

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
2. Write **Sales trajectory**, **What's driving it** and **How growth is financed**, as defined in the **Output** section.
3. Save the read with the Write tool at `AI Watchlist 2.0/output/part3_growth/11_current_growth_read/{SYMBOL}_current_growth_read.md`, in the format shown in the **Output** section.
4. Move to the next company. Report your progress after every ten companies.

### 3. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `current_growth_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each read file,** with the heading copied from the first line of the sources file:
  ```
  # SYMBOL: Company Name

  ## Sales trajectory

  ## What's driving it

  ## How growth is financed
  ```
- **Sales trajectory** (one paragraph, up to 200 words): how fast sales are growing now, over the trailing year and the latest quarters; whether that growth is speeding up or slowing down; how steady it has been; and how today's growth compares with the company's own history over the last five years.
- **What's driving it** (one paragraph, up to 200 words):
  - which segments, products or markets account for the growth, where the revenue breakdown shows it;
  - how much of it came from acquisitions, judged from the acquisition spending and the timing of jumps in sales;
  - whether part of it comes from an easy comparison with a weak period a year earlier;
  - whether gross margin rising with sales suggests that part of the growth comes from higher prices rather than more volume. This is a possibility to note, not a conclusion.
- **How growth is financed** (one paragraph, up to 100 words): whether the company's own cash (free cash flow) pays for its growth and acquisitions, or whether falling net cash, rising net debt or a rising share count shows that debt or new shares fill the gap.
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Reading a change in growth without its level.** Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- **Judging acceleration by whether growth is fast or rising.** Acceleration is the change in growth, not growth itself. Read it from the actual sequence of periods: +5pp, then +19pp, then +7pp is speeding up each time, but the speed-up peaked in the second period.
- **Treating one quarter as a trend.** One quarter is a signal; a trend needs several.
- **Taking an acceleration at face value when it comes from an easy comparison.** Growth measured against a weak period a year earlier looks faster than the business is.
- **Discounting acquired growth.** Say how much of the growth came from acquisitions, but acquired revenue still counts.
- **Treating the revenue breakdown as the whole business.** Where it is incomplete, say what share of sales it covers, and do not treat the rest as zero.
- **Building on figures that don't fit together.** The figures come from FMP, and some are missing (n/a) or inconsistent. Say so, and do not draw conclusions from them.
- **Judging the financing.** Say what pays for the growth, not whether the company's finances are healthy. A later step judges that.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the sources file and what you know about the company. Label any point from your own knowledge "(background knowledge)".
- State the figures behind each point. Choose the figures that prove the point, not every figure available.
- Write in complete sentences, without a summary rating or label.
- Do not judge how much the company could grow, how much of its growth is AI, or how attractive it is. Later steps do that.
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Current Growth Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter the sources files. Write only the read files and the done mark in `current_growth_read_batches.md`.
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
