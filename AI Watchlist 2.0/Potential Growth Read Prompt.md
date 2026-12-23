# Potential Growth Read Prompt

**Potential growth read** asks one question about each company: could AI drastically increase the company's sales?

The read answers it in four parts: the AI opportunity, the company's ability to execute, the impact on its sales, and the timing.

This read extrapolates. The current growth read covers the growth that already shows; this read reasons beyond it, to what AI could do for the company, and why.

## Inputs
- **`potential_growth_read_batches.md`:** the companies to read, one line per batch of up to 10, each with its sub-sectors, e.g. `Batch 7: ANET (networking, racks), CSCO (networking), ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`AI Sub-Sectors.md`:** describes each AI sub-sector: what it is, the companies in it, and its upside and downsides.
- **`{SYMBOL}_ai_role_read.md`:** what the company does in AI today, its other businesses, and what it is well positioned to do in AI.
- **`{SYMBOL}_current_growth_read.md`:** the company's sales over the last four quarters, whether AI is driving substantial sales growth at the company now or in the near term, and whether that growth can last.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `potential_growth_read_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part3_growth/10_growth_sources/potential_growth_read_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols, each company's sub-sectors and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read the AI sub-sectors
Read `AI Sub-Sectors.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Sub-Sectors.md" <chunk number> <<'PY'`

### 3. Read and write each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_ai_role_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/6_ai_role_read/{SYMBOL}_ai_role_read.md" <chunk number> <<'PY'`
2. Read `{SYMBOL}_current_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/11_current_growth_read/{SYMBOL}_current_growth_read.md" <chunk number> <<'PY'`
3. Write **The AI opportunity**, **Ability to execute**, **Impact on sales** and **Timing**, as defined in the **Output** section.
4. Save the read with the Write tool at `AI Watchlist 2.0/output/part3_growth/12_potential_growth_read/{SYMBOL}_potential_growth_read.md`, in the format shown in the **Output** section.
5. Move to the next company.

### 4. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `potential_growth_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
The read answers the question ***Could AI drastically increase the company's sales?*** in four sections: the AI opportunity, the company's ability to execute, the impact on its sales, and the timing.

- **Each read file,** with the heading copied from the first line of the AI role read:
  ```
  # SYMBOL: Company Name

  ## The AI opportunity

  ## Ability to execute

  ## Impact on sales

  ## Timing
  ```
- **The AI opportunity** (one to three paragraphs, up to 300 words):
  - Where are the company's sub-sectors heading, and what upside is AI creating in them?
  - How well positioned is the company to benefit from that upside, given its AI work today, its core competencies and its capabilities?
- **Ability to execute** (one to three paragraphs, up to 300 words):
  - Would benefiting from AI extend the company's current businesses, or require building something new or reinventing the company?
  - Do the company's capabilities and track record show it could build something substantial, rather than an add-on?
- **Impact on sales** (one to two paragraphs, up to 200 words):
  - Set against the company's sales today, could AI transform the company's sales, or add at the margin?
- **Timing** (one to two paragraphs, up to 200 words):
  - Given the company's size, its core competencies and what it is already doing in AI, when could AI growth start to show in the company's sales?
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Limiting the read to growth that already shows.** This read covers what AI could do for the company, whether or not any of it has shown yet.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the input files and what you know about the company. Label any point from your own knowledge "(background knowledge)". Where an input read marks a point as background knowledge, keep the marking when you use it.
- Write in complete sentences, without a summary rating or label.
- Use only the files this prompt names. Do not look anything up.
- Never alter `AI Sub-Sectors.md` or the input reads. Write only the read files and the done mark in `potential_growth_read_batches.md`.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Potential Growth Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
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

