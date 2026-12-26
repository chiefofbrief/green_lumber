# Valuation Read Prompt

**Valuation read** asks one question about each company: what is the gap between the company's price and its growth?

The read answers it in three parts, each built on the one before: what the price reflects; the gap between the price and the company's current growth; and the gap between the price and its potential growth. The gap can run either way: the price can be low or high for the growth. Later steps look for the widest gaps, so where the gap is wide, say so plainly.

You describe each company; you do not judge it. Later steps build on your read, so it must be accurate and grounded in the evidence.

## Inputs
- **`valuation_read_batches.md`:** the companies to read, one line per batch of up to 10, e.g. `Batch 7: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_valuation_sources.md`:** the company's price and multiples today; its share price, sales, gross margin, net income and multiples over the last 8 quarters; and its gross margin over the last ten years. A legend explains every figure.
- **`{SYMBOL}_current_growth_read.md`:** the company's sales over the last four quarters, whether AI is driving substantial sales growth at the company now or in the near term, and whether that growth can last.
- **`{SYMBOL}_potential_growth_read.md`:** what AI could do for the company's sales, in four sections: the AI opportunity, the company's ability to execute, the impact on its sales, and the timing.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `valuation_read_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part4_financial_status_valuation/18_valuation_sources/valuation_read_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read and write each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_valuation_sources.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part4_financial_status_valuation/18_valuation_sources/{SYMBOL}_valuation_sources.md" <chunk number> <<'PY'`
2. Read `{SYMBOL}_current_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/11_current_growth_read/{SYMBOL}_current_growth_read.md" <chunk number> <<'PY'`
3. Read `{SYMBOL}_potential_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/12_potential_growth_read/{SYMBOL}_potential_growth_read.md" <chunk number> <<'PY'`
4. Write **What the price reflects**, **The price against current growth** and **The price against potential growth**, as defined in the **Output** section.
5. Save the read with the Write tool at `AI Watchlist 2.0/output/part4_financial_status_valuation/19_valuation_read/{SYMBOL}_valuation_read.md`, in the format shown in the **Output** section.
6. Move to the next company.

### 3. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `valuation_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
The read answers the question ***What is the gap between the company's price and its growth?*** in three sections, each built on the one before.

- **Each read file,** with the heading copied from the first line of the sources file:
  ```
  # SYMBOL: Company Name

  ## What the price reflects

  ## The price against current growth

  ## The price against potential growth
  ```
- **What the price reflects** (one to two paragraphs, up to 200 words): what are the company's multiples today, and what has the price been reflecting?
  - **The multiples.** EV/sales and P/E show how much investors pay for each dollar of sales and of earnings. EV/sales leads, because every company has it. P/E is n/a when net income is zero or negative, and can be very high when earnings are thin or a company has only just turned profitable, so use it alongside EV/sales where earnings are meaningful. Two things can make the multiples mislead:
    - **One-off earnings.** P/E is the market cap over the last four quarters' reported (GAAP) net income, both in US dollars, so acquisition costs or one-off charges and gains can push it up or down.
    - **Margins far from their usual level.** The multiples are measured at today's margins: well above the usual level, they look cheaper than they would at normal margins; well below it, more expensive. Gross margin vs 5-yr low shows how far the last four quarters' gross margin is above its lowest yearly level of the last five years; a negative figure means it is below all of them. Where fewer than five years are available, the figure says how many it covers. The five-year low may itself have been an unusual year, abnormally low or high, so check today's margin against the ten-year history.
  - **How the price got here:** how the price and the multiples have moved against the company's sales over the last two years, and in the last month. The growth reads cover the company up to its latest quarter, but the price is today's, so a large recent move may reflect news the reads do not include.
- **The price against current growth** (one to two paragraphs, up to 200 words): what is the gap between the price and the company's current growth?
  - Set the price against the growth the current growth read describes, including whether it can last. A high multiple can be justified when fast growth is likely to last. When the growth is modest, or may not last, the same multiple means the price already counts most of that growth.
- **The price against potential growth** (one to two paragraphs, up to 200 words): what is the gap between the price and the company's potential growth?
  - Set the price against what the potential growth read says AI could do for the company's sales. A high multiple can be justified when exceptional growth is still ahead, but potential that is uncertain or years away counts for less in today's price. Extreme multiples leave little room for a shortfall, even when growth is strong.
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Judging a multiple without regard to the kind of business.** A multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.
- **Mixing the two growth reads.** The price against current growth draws only on the current growth read, and the price against potential growth only on the potential growth read.
- **Building on figures that don't fit together.** The figures come from FMP, and some are missing (n/a) or inconsistent. Where a figure looks wrong, say so, and do not draw conclusions from it.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the input files and what you know about the company. Label any point from your own knowledge "(background knowledge)". Where an input read marks a point as background knowledge, keep the marking when you use it.
- Cite the evidence behind each statement, such as figures and points from the growth reads, in whatever form reads best. Choose the evidence that proves the point, not every figure available.
- Inferences are fine if they are supported by the inputs and worded as inferences. Numbers worked out from the inputs are fine if you say how you got them.
- Write in complete sentences, without a summary rating or label.
- Do not compare the company with others.
- Use only the files this prompt names. Do not look anything up.
- Never alter the input files. Write only the read files and the done mark in `valuation_read_batches.md`.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Valuation Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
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
