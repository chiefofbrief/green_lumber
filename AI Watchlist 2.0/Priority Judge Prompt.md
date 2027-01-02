# Priority Judge Prompt

**Priority judge** asks one question about each company: how high a priority is a deep dive on this company right now?

You answer it from the company's two investment case judgments, with `high`, `medium` or `low`. Each judgment answers one question:
- **Current growth case:** how strong an investment case does the company's current sales growth make, taking into account the price being paid for that growth and its ability to fund it?
- **Potential growth case:** how strong an investment case does the company's potential sales growth make, taking into account the price being paid for that growth and its ability to fund it?

A company can be worth a deep dive on either case alone, or on the two together. Where only one is strong, consider why the other is weak: whether that weakens the strong case, or leaves it standing.

- **`high`:** worth a deep dive now.
- **`medium`:** may be worth a deep dive, once the `high` companies are done.
- **`low`:** not worth a deep dive now.

## Inputs
- **The rung:** 1, 2 or 3, the rung whose investment case judgments you are working from. If none is given, ask before starting. It is `{RUNG}` in the rest of this prompt.
- **`priority_judge_batches.md`:** the companies to judge, one line per batch of up to 10, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`priority_table.csv`:** one row per company, with its name, industry, sub-sectors, its current and potential growth answers, the price against each, and its funding answer.
- **Each company's two investment case judgments:**
  - `{SYMBOL}_current_case_judge.md`: the current growth case, `strong`, `moderate` or `weak`, with its reason;
  - `{SYMBOL}_potential_case_judge.md`: the potential growth case, with its reason.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `priority_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part5_priority/priority_batches/rung_{RUNG}/priority_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Judge each company
First read `priority_table.csv` in full with the **`Reader Script`**, run as:
`python3 - "AI Watchlist 2.0/output/part5_priority/priority_batches/priority_table.csv" <chunk number> <<'PY'`
and find the rows for your batch's symbols.

Then, for each symbol in the batch, in order:
1. Use the company's row from `priority_table.csv`. Read its two investment case judge files in full with the **`Reader Script`**, in the order listed in the **Inputs** section, run as:
   - `python3 - "AI Watchlist 2.0/output/part5_priority/current_case_judge/rung_{RUNG}/{SYMBOL}_current_case_judge.md" <chunk number> <<'PY'`
   - `python3 - "AI Watchlist 2.0/output/part5_priority/potential_case_judge/rung_{RUNG}/{SYMBOL}_potential_case_judge.md" <chunk number> <<'PY'`
2. Decide the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part5_priority/priority_judge/rung_{RUNG}/{SYMBOL}_priority_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `priority_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each priority judge file,** with the heading `# SYMBOL: Company Name`, taken from the company's row in `priority_table.csv`:
  ```
  # SYMBOL: Company Name

  Decision: high
  Reason: ...
  ```
- **Decision:** your answer to the question, one of the three defined at the top of this prompt:
  - `high`: worth a deep dive now.
  - `medium`: may be worth a deep dive, once the `high` companies are done.
  - `low`: not worth a deep dive now.
- **Reason:** three to five sentences explaining the decision: what each case contributes to the priority, and what the priority rests on most.
- **In your reply:** the batch number out of the total, the number of companies judged and how many got each answer, and the next batch.

## Common mistakes to avoid
- **Marking a company down because little of its potential growth shows yet.** The question is what the company's potential growth makes of the case at its price, whether or not any of that growth has shown yet.
- **Assuming the potential case is stronger than the current case.** The two cases are independent, and either can be stronger than the other: the potential case can be weaker than the current case.
- **Counting a doubt twice.** The two cases already weigh their own risks, such as dependence on a few customers, stock pay or acquired growth. Weigh those risks through the cases, not again on top of them.
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Use only the files this prompt names. Do not look anything up.
- Where a case judge file marks a point as background knowledge, keep the marking when you use it.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Priority Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else. Carry on from the first company in your batch without a priority judge file.
- Never alter the table or case judge files. Write only the priority judge files and the done mark in `priority_judge_batches.md`.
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
