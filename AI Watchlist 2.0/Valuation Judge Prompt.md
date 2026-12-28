# Valuation Judge Prompt

**Valuation judge** asks one question about each company: what is the gap between the company's price and its growth?

You answer it twice from the company's valuation read, once against its current growth and once against its potential growth, each with `well below`, `below`, `in line`, `above` or `well above`.

## Inputs
- **`valuation_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_valuation_read.md`:** one file per company. It describes the gap between the company's price and its growth, in three sections: what the price reflects, the price against current growth, and the price against potential growth.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `valuation_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part4_funding_valuation/20_funding_valuation_judge_batches/valuation_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_valuation_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part4_funding_valuation/19_valuation_read/{SYMBOL}_valuation_read.md" <chunk number> <<'PY'`
2. Decide the **Current growth** and **Potential growth** answers, and write a **Reason** for each, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part4_funding_valuation/21_valuation_judge/{SYMBOL}_valuation_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `valuation_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each judge file,** with the heading copied from the first line of the company's read:
  ```
  # SYMBOL: Company Name

  Current growth: below
  Current growth reason: ...

  Potential growth: in line
  Potential growth reason: ...
  ```
- **Current growth** and **Potential growth:** your answer for each, one of:
  - `well below`: the price assumes far less growth than the read supports.
  - `below`: the price assumes somewhat less growth than the read supports.
  - `in line`: the price roughly matches the growth the read supports.
  - `above`: the price assumes somewhat more growth than the read supports.
  - `well above`: the price assumes far more growth than the read supports.

  The read states which way each gap runs and how wide it is. Decide from the whole section, not only that statement: where the read's own evidence clearly points to a different answer, give that answer and say why in the Reason.
- **Current growth reason** and **Potential growth reason:** three to five sentences each, explaining the answer. Say what the price assumes, what growth that read supports, and how wide the gap between them is.
- **In your reply:** the batch number out of the total, the number of companies judged, how many got each answer for current growth and for potential growth, and the next batch.

## Common mistakes to avoid
- **Assuming potential growth is more than current growth.** The two growth reads are independent, and either can support more growth than the other: potential growth can be lower than current growth. Judge the price against each read on its own, so it can sit below one and in line with or above the other.
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Valuation Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter the read files. Write only the judge files and the done mark in `valuation_judge_batches.md`.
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
