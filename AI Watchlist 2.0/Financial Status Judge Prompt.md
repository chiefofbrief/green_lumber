# Financial Status Judge Prompt

**Financial status judge** asks one question about each company: can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?

You answer it from the company's financial status read, with `yes, even in a downturn`, `yes, only in good times`, `no, but funded` or `no`.

## Inputs
- **`financial_status_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_financial_status_read.md`:** one file per company. It describes whether the company can fund its own growth from the cash its business generates, in three sections: how much it reinvests and whether its own cash pays for it, how dependable that cash is, and what fills the gap and whether it could hold up in a downturn.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `financial_status_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part4_funding_valuation/20_funding_valuation_judge_batches/financial_status_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_financial_status_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part4_funding_valuation/17_financial_status_read/{SYMBOL}_financial_status_read.md" <chunk number> <<'PY'`
2. Decide the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part4_funding_valuation/21_financial_status_judge/{SYMBOL}_financial_status_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `financial_status_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each judge file,** with the heading copied from the first line of the company's read:
  ```
  # SYMBOL: Company Name

  Decision: yes, even in a downturn
  Reason: ...
  ```
- **Decision:** your answer to the question, one of:
  - `yes, even in a downturn`: the cash the company's business generates pays for its growth, and would still pay for it in a downturn. That cash is dependable, and the company could carry its debt through a fall in sales.
  - `yes, only in good times`: the cash its business generates pays for its growth now, but a downturn could strain it. That cash may not be dependable, or the company could struggle to carry its debt through a fall in sales.
  - `no, but funded`: the cash its business generates does not yet pay for its growth, but the company has years of cash in hand, or steady access to money, to keep funding it.
  - `no`: the cash its business generates does not pay for its growth, and the company depends on raising new money soon to keep funding it.
- **Reason:** three to five sentences explaining the decision. Say whether the cash the company's business generates pays for its growth. If it does, say whether that would hold in a downturn. If it does not, say how the company funds the rest, and for how long.
- **In your reply:** the batch number out of the total, the number of companies judged and how many got each answer, and the next batch.

## Common mistakes to avoid
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Financial Status Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter the read files. Write only the judge files and the done mark in `financial_status_judge_batches.md`.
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
