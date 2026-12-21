# AI Role Judge Prompt

**AI Role judge** answers one thing about each company: does it belong on a watchlist of AI companies?

To answer it, ask: based on its AI Role read, does the company have a meaningful role in the AI sub-sectors today, or a credible path to meaningfully benefit from their growth, and in which sub-sectors? Meaningful means large enough to matter to the company as a whole.

Each AI Role read describes a company without judging it. You decide, from the read, which sub-sectors each company's role sits in, and whether to keep the company. The growth step that follows judges how much each kept company could grow, so you do not.

## Inputs
- **`ai_role_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`AI Sub-Sectors.md`:** describes each AI sub-sector: what it is, the companies in it, and its upside and downsides.
- **`{SYMBOL}_ai_role_read.md`:** one file per company, starting with `# SYMBOL: Company Name`, in three sections:
  - **What it does in AI today:** what the company supplies to the AI sub-sectors, and the AI it builds and runs itself, with the figures, investments and management's plans the sources show.
  - **Its other businesses:** its main businesses outside AI, how large they are, and what they show about its capabilities.
  - **What it is well positioned to do in AI:** what its AI work and capabilities set it up to do.

  Each read cites its evidence. Points from the writer's own knowledge are labeled "(background knowledge)".

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `ai_role_judge_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/7_ai_role_judge_batches/ai_role_judge_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read the AI sub-sectors
Read `AI Sub-Sectors.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Sub-Sectors.md" <chunk number> <<'PY'`

### 3. Judge each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_ai_role_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/6_ai_role_read/{SYMBOL}_ai_role_read.md" <chunk number> <<'PY'`
2. Decide the **Sub-sectors** and the **Decision**, and write the **Reason**, as defined in the **Output** section.
3. Save the file with the Write tool at `AI Watchlist 2.0/output/part2_confirmed_ai_companies/8_ai_role_judge/{SYMBOL}_ai_role_judge.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 4. Mark the batch done
After the last company's file is saved, use the Edit tool to make the batch's line in `ai_role_judge_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each judge file,** with the heading copied from the first line of the company's read:
  ```
  # SYMBOL: Company Name

  Sub-sectors: processors, networking
  Decision: keep
  Reason: ...
  ```
- **Sub-sectors:** the sub-sectors in `AI Sub-Sectors.md` where the company's AI role or path sits.
  - One or more, separated by commas, using these names: networking, power, electrical, wafers, cooling, data, trust, runtime, processors, racks, memory, tools.
  - Leave out sub-sectors it only touches in passing.
  - Write `none` if the company has no AI role, or if its role fits no sub-sector.
- **Decision:** `keep` or `drop`, your answer to the question. Work through the two questions below in order. The last bullets of each say when to drop the company; otherwise keep it.
  - **Is the role real?**
    - A company takes part in AI in either of two ways: by supplying the AI sub-sectors, or by building and running AI itself: its own models, its AI products, or data that powers them.
    - Using AI is not a role. A company that buys AI tools to cut its own costs is a customer of AI. It counts only if AI is part of what it sells, or its data and models are a product.
    - If the read shows no AI role and no capabilities that fit a sub-sector, in the filings, the news or background knowledge, **drop the company**.
  - **Is it meaningful?**
    - Judge the AI role by how much of the business it is or could become. Use its share of revenue where the figures show it reliably. Where they do not, judge from the company's size and what it sells, invests in and plans: the larger the company, the larger an AI business must be to matter. A small product line inside a large company is not meaningful today, though it may still have a path.
    - A credible path can rest on AI work already under way, or on capabilities that closely fit a sub-sector: its data, technology, customers or distribution. Activity makes a path stronger. Strong capabilities with no AI activity at all can still be a path, but at this stage the absence counts against it, so keep the company only where the fit is close. General statements such as "we are exploring AI" are not a path.
    - Do not judge how much the company will grow. The growth step does that.
    - Where the read shows an AI role or path but not whether it is large enough to matter, **keep the company**, and say so in the reason.
    - If the role is not meaningful today and the read shows no credible path to making it so, **drop the company**.
- **Reason:** two to four sentences: the AI role today or the path, why it is or is not large enough to matter, and the fact that decided it. For a kept company with no sub-sector, say what its role is.
- **In your reply:** the batch number out of the total, the number of companies judged, kept and dropped, and the next batch.

## Common mistakes to avoid
- **Judging by how much the read talks about AI.** A read can mention AI often because of risk factors or the company's own use of AI, and say little because a small company's sources are thin. Judge what the company does and can do.
- **Treating thin coverage as evidence against.** The news covers only 13 weeks, and covers large companies far more than small ones. For a smaller company, a sparse read is missing information, not a missing role.
- **Favouring what already shows in results.** A role or path can matter before it shows in revenue.
- **Holding digital paths to a different bar than physical ones.** Physical roles often show up in orders now; digital ones often show up in products and plans. Do not assume the digital upside comes later or is less certain.
- **Judging a company against the others in its batch.** The batch is sorted by industry, so similar companies come one after another. Judge each one against the question alone, not against the companies before it.
- **Judging the later companies less carefully than the early ones.**

## Rules
- Judge each company from its read and what you know about it. Label any point from your own knowledge "(background knowledge)" in the reason.
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/AI Role Judge Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter `AI Sub-Sectors.md` or the read files. Write only the judge files and the done mark in `ai_role_judge_batches.md`.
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
