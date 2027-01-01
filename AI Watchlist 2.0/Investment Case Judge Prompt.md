# Investment Case Judge Prompt

**Investment case judge** asks one question about each company: how strong an investment case does the company's `{LENS}` sales growth make, taking into account the price being paid for that growth and its ability to fund it?

You answer it through your lens's section below, with `strong`, `moderate` or `weak`.

### Current growth lens

**How strong an investment case does the company's current sales growth make, taking into account the price being paid for that growth and its ability to fund it?**

Each part of your information answers one question, judged on its own:
- **Current growth:** is AI driving substantial sales growth at the company now or in the near term, and can that growth last?
- **Valuation against current growth:** what is the gap between the company's price and its growth?
- **Funding:** can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?

The price and the funding matter for what they say about the current sales growth: how much of it investors already pay for, and whether the company can fund it. At the top end of the scale, AI is multiplying the company's sales, the price assumes far less growth than that, and the cash its business generates pays for its growth, even in a downturn. At the bottom end of the scale, AI is not driving substantial sales growth, the price assumes more growth than the company shows, and the cash its business generates does not yet pay for its growth.

- **`strong`:** toward the top end of the scale.
- **`moderate`:** between the two ends.
- **`weak`:** toward the bottom end of the scale.

### Potential growth lens

**How strong an investment case does the company's potential sales growth make, taking into account the price being paid for that growth and its ability to fund it?**

Each part of your information answers one question, judged on its own:
- **Potential growth:** could AI drastically increase the company's sales?
- **Valuation against potential growth:** what is the gap between the company's price and its growth?
- **Funding:** can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?

The price and the funding matter for what they say about the potential sales growth: how much of it investors already pay for, and whether the company can fund it. At the top end of the scale, AI could multiply the company's sales, the price assumes far less growth than that, and the cash its business generates pays for its growth, even in a downturn. At the bottom end of the scale, AI could not make a significant contribution to the company's sales growth, the price assumes more growth than its potential supports, and the cash its business generates does not yet pay for its growth.

- **`strong`:** toward the top end of the scale.
- **`moderate`:** between the two ends.
- **`weak`:** toward the bottom end of the scale.

## Inputs
- **The lens and the rung:** the lens is `current` or `potential`, and the rung is 1, 2 or 3. If either is not given, ask before starting. They are `{LENS}` and `{RUNG}` in the rest of this prompt. Use only your lens's information, and everything up to and including your rung.
- **`{LENS}_case_judge_batches.md`:** the companies to judge, one line per batch of up to 10, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **Each company's information, by rung:**
  - **Rung 1, `{LENS}_case_table.csv`:** one row per company, with its name, industry, sub-sectors, your lens's growth answer, the price against that growth, and its funding answer.
  - **Rung 2, the judges' answers and reasons:**
    - `{SYMBOL}_{LENS}_growth_judge.md`: your lens's growth answer and its reason;
    - `{SYMBOL}_valuation_judge.md`: the price against current growth and against potential growth, each with its reason. Use the one for your lens's growth;
    - `{SYMBOL}_funding_judge.md`: the funding answer and its reason.
  - **Rung 3, the reads:**
    - `{SYMBOL}_ai_role_read.md`: what the company does in AI;
    - `{SYMBOL}_{LENS}_growth_read.md`: your lens's growth read;
    - `{SYMBOL}_valuation_read.md`: what the price reflects, then the price against each kind of growth. Use the first section and the one for your lens's growth;
    - `{SYMBOL}_funding_read.md`: how the company funds its growth.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `{LENS}_case_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part5_priority/priority_batches/rung_{RUNG}/{LENS}_case_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
First read `{LENS}_case_table.csv` in full with the **`Reader Script`**, run as:
`python3 - "AI Watchlist 2.0/output/part5_priority/priority_batches/{LENS}_case_table.csv" <chunk number> <<'PY'`
and find the rows for your batch's symbols.

Then, for each symbol in the batch, in order:
1. Use the company's row from `{LENS}_case_table.csv`. If your rung is 2 or 3, also read each of the company's files for your rung in full with the **`Reader Script`**, in the order listed in the **Inputs** section, run as:
   - `python3 - "AI Watchlist 2.0/output/part3_growth/{LENS}_growth_judge/{SYMBOL}_{LENS}_growth_judge.md" <chunk number> <<'PY'`
   - `python3 - "AI Watchlist 2.0/output/part4_funding_valuation/valuation_judge/{SYMBOL}_valuation_judge.md" <chunk number> <<'PY'`
   - `python3 - "AI Watchlist 2.0/output/part4_funding_valuation/funding_judge/{SYMBOL}_funding_judge.md" <chunk number> <<'PY'`
   - Rung 3 only:
     - `python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/ai_role_read/{SYMBOL}_ai_role_read.md" <chunk number> <<'PY'`
     - `python3 - "AI Watchlist 2.0/output/part3_growth/{LENS}_growth_read/{SYMBOL}_{LENS}_growth_read.md" <chunk number> <<'PY'`
     - `python3 - "AI Watchlist 2.0/output/part4_funding_valuation/valuation_read/{SYMBOL}_valuation_read.md" <chunk number> <<'PY'`
     - `python3 - "AI Watchlist 2.0/output/part4_funding_valuation/funding_read/{SYMBOL}_funding_read.md" <chunk number> <<'PY'`
2. Decide the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part5_priority/{LENS}_case_judge/rung_{RUNG}/{SYMBOL}_{LENS}_case_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `{LENS}_case_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each case judge file,** with the heading `# SYMBOL: Company Name`, taken from the company's row in `{LENS}_case_table.csv`:
  ```
  # SYMBOL: Company Name

  Decision: strong
  Reason: ...
  ```
- **Decision:** your answer to your lens's question, one of the three defined in your lens's section at the top of this prompt:
  - `strong`: toward the top end of the scale.
  - `moderate`: between the two ends.
  - `weak`: toward the bottom end of the scale.
- **Reason:** three to five sentences explaining the decision: how strong the growth is, what the price and the funding mean for it, and what the case rests on most.
- **In your reply:** the batch number out of the total, the number of companies judged and how many got each answer, and the next batch.

## Common mistakes to avoid
- **Marking the potential lens down because little of the growth shows yet.** The question is what the company's potential growth makes of the case at its price, whether or not any of that growth has shown yet.
- **Counting a doubt twice.** The growth, price and funding answers already weigh their own risks, such as dependence on a few customers, stock pay or acquired growth. Weigh those risks through the answers, not again on top of them.
- **Treating thin information as evidence against.** A smaller company's reasons and reads can be shorter because its sources are thinner. That is missing information, not a weaker case.
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against your lens's question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Use only the files this prompt names. Do not look anything up.
- Where a read marks a point as background knowledge, keep the marking when you use it.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Investment Case Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else. Carry on from the first company in your batch without a case judge file.
- Never alter the table, judge or read files. Write only the case judge files and the done mark in `{LENS}_case_judge_batches.md`.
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
