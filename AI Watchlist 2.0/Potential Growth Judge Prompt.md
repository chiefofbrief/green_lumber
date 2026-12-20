# Potential Growth Judge Prompt

**Potential growth judge** asks one question about each company: does it have high potential for sales growth from AI? High means the AI growth still ahead of the company is large enough to drastically increase its total sales.

Each potential growth read describes a company without judging it: its AI growth opportunity, the growth it's capturing now, and the growth still ahead. You decide from the read whether the company has high potential, and keep it or drop it. Later steps assess the kept companies' valuation and financial status, so you do not.

## Inputs
- **`potential_growth_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_potential_growth_read.md`:** one file per company, starting with `# SYMBOL: Company Name`, in three sections:
  - **Its AI growth opportunity:** how much AI growth could reach the company, given the sub-sectors it is in and where it sits in them.
  - **The growth it's capturing now:** how much of its AI growth opportunity the company is already capturing in its sales.
  - **The growth still ahead:** how much of its AI growth opportunity is still ahead of the company, beyond what it is already capturing.

  Each read cites its evidence. Points from the writer's own knowledge are labeled "(background knowledge)".

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `potential_growth_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part3_growth/14_potential_growth_judge_batches/potential_growth_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_potential_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/13_potential_growth_read/{SYMBOL}_potential_growth_read.md" <chunk number> <<'PY'`
2. Decide the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part3_growth/15_potential_growth_judge/{SYMBOL}_potential_growth_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `potential_growth_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each judge file,** with the heading copied from the first line of the company's read:
  ```
  # SYMBOL: Company Name

  Decision: keep
  Reason: ...
  ```
- **Decision:** `keep` or `drop`, your answer to the question. Keep the company if the AI growth still ahead of it is large enough to drastically increase its total sales; otherwise drop it.
  - **Size.** Judge the growth the company could add to its sales, not the company's size. A small company clears the bar more easily, but being small is not enough, and a large company is not excluded for being large.
  - **Growth already showing.** Fast growth today is strong evidence that the company can capture its opportunity, but the bar is the growth still ahead. Fast growth now with little still ahead does not clear it, and little showing yet does not rule a company out if the growth still ahead is large.
  - **Growth that may not last.** Where the read shows that part of today's growth may be temporary, count only what can last toward the growth still ahead.
- **Reason:** three to five sentences: why the AI growth still ahead of the company is or is not large enough to drastically increase its total sales, citing the facts from the read that decided it.
- **In your reply:** the batch number out of the total, the number of companies judged, kept and dropped, and the next batch.

## Common mistakes to avoid
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the company's valuation or financial status.** Later steps do that.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Judge each company from its read. Take the read's account of its sub-sectors and where their demand is growing as given: it reflects our view of the AI landscape, so do not replace it with your own.
- Where you use a point the read marks "(background knowledge)", keep the marking in the reason.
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
