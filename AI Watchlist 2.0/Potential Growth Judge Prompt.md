# Potential Growth Judge Prompt

**Potential growth judge** asks one question about each company: could AI drastically increase the company's sales?

You answer it from the company's potential growth read, with `yes`, `yes, extreme` or `no`.

## Inputs
- **`potential_growth_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_potential_growth_read.md`:** one file per company. It reasons about what AI could do for the company's sales, in four sections: the AI opportunity, the company's ability to execute, the impact on its sales, and the timing.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `potential_growth_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part3_growth/13_growth_judge_batches/potential_growth_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_potential_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/12_potential_growth_read/{SYMBOL}_potential_growth_read.md" <chunk number> <<'PY'`
2. Decide the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part3_growth/14_potential_growth_judge/{SYMBOL}_potential_growth_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `potential_growth_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each judge file,** with the heading copied from the first line of the company's read:
  ```
  # SYMBOL: Company Name

  Decision: yes
  Reason: ...
  ```
- **Decision:** your answer to the question, one of:
  - `yes`: AI could drastically increase the company's sales, changing how fast they grow and making them much larger than they are today.
  - `yes, extreme`: a `yes` where AI could change the company's trajectory: what AI alone could add matches or exceeds the company's whole business today.
  - `no`: AI could add to the company's sales only at the margin, or not at all.
- **Reason:** three to five sentences explaining the decision: how much AI could add to the company's sales against their size today, and what in the read supports that.
- **In your reply:** the batch number out of the total, the number of companies judged and how many got each answer, and the next batch.

## Common mistakes to avoid
- **Saying no because little shows yet.** The question is what AI could do for the company's sales, whether or not any of it has shown yet.
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Potential Growth Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter the read files. Write only the judge files and the done mark in `potential_growth_judge_batches.md`.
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
