# Current Growth Judge Prompt

**Current growth judge** asks one question about each company: is AI driving substantial sales growth at the company now or in the near term, and can that growth last?

You answer it from the company's current growth read, with `yes`, `yes, more than double` or `no`.

## Inputs
- **`current_growth_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_current_growth_read.md`:** one file per company. It describes how the company's sales are growing and what is driving them, in four sections: how fast sales are growing, growth coming in the near term, how much of the growth is AI, and whether the growth can last.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `current_growth_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part3_growth/13_growth_judge_batches/current_growth_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_current_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/11_current_growth_read/{SYMBOL}_current_growth_read.md" <chunk number> <<'PY'`
2. Decide the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part3_growth/14_current_growth_judge/{SYMBOL}_current_growth_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `current_growth_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each judge file,** with the heading copied from the first line of the company's read:
  ```
  # SYMBOL: Company Name

  Decision: yes
  Reason: ...
  ```
- **Decision:** your answer to the question, one of:
  - `yes`: AI is a main reason the company's sales are growing substantially now or in the near term, and the growth can last.
  - `yes, more than double`: a `yes` where AI is changing the company's trajectory, with sales more than doubling now or in the near term.
  - `no`: the company's sales are not growing substantially now or in the near term, AI is not a main reason, or the growth may not last.
- **Reason:** three to five sentences explaining the decision: how fast the company's sales are growing now and in the near term, how much of that growth is AI, and whether it can last.
- **In your reply:** the batch number out of the total, the number of companies judged and how many got each answer, and the next batch.

## Common mistakes to avoid
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Current Growth Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter the read files. Write only the judge files and the done mark in `current_growth_judge_batches.md`.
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
