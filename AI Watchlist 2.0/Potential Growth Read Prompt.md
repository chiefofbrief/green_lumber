# Potential Growth Read Prompt

**Potential growth read** asks one question about each company: how much sales growth does the company have ahead of it from AI?

The read answers it in three parts: its AI growth opportunity (the growth its sub-sectors offer it, given where it sits); the growth it's capturing now (how much of that opportunity already shows in its sales); and the growth still ahead (what remains, whether today's growth can last, and whether the company is set up to capture it).

You describe each company; you do not judge it. The next step decides from your read whether each company has high growth potential, so the read must be accurate, complete and grounded in evidence.

## Inputs
- **`potential_growth_read_batches.md`:** the companies to read, one line per batch of up to 10, e.g. `Batch 7: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`AI Sub-Sectors.md`:** describes each AI sub-sector: what it is, the companies in it, and its upside and downsides.
- **`{SYMBOL}_ai_role_read.md`:** what the company does in AI today, its other businesses, and what it is well positioned to do in AI.
- **`{SYMBOL}_current_growth_read.md`:** how the company's sales are growing now: the sales trajectory, what's driving it, and how the growth is financed.
- **`{SYMBOL}_potential_growth_sources.md`:** the AI sub-sectors the company was confirmed in, its size (sales TTM and market cap), its investment figures (capex, D&A and R&D) with a legend explaining them, and filing passages on contracted demand, AI investments and customer concentration. A company with no SEC filings in the last two years is flagged "No SEC filings". A company that reports every six months is flagged; its periods are half-years.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `potential_growth_read_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part3_growth/12_potential_growth_sources/potential_growth_read_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read the AI sub-sectors
Read `AI Sub-Sectors.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Sub-Sectors.md" <chunk number> <<'PY'`

### 3. Read and write each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_ai_role_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/6_ai_role_read/{SYMBOL}_ai_role_read.md" <chunk number> <<'PY'`
2. Read `{SYMBOL}_current_growth_read.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/11_current_growth_read/{SYMBOL}_current_growth_read.md" <chunk number> <<'PY'`
3. Read `{SYMBOL}_potential_growth_sources.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part3_growth/12_potential_growth_sources/{SYMBOL}_potential_growth_sources.md" <chunk number> <<'PY'`
4. Write **Its AI growth opportunity**, **The growth it's capturing now** and **The growth still ahead** as defined in the **Output** section.
5. Save the read with the Write tool at `AI Watchlist 2.0/output/part3_growth/13_potential_growth_read/{SYMBOL}_potential_growth_read.md`, in the format shown in the **Output** section.
6. Move to the next company. After the fifth and the tenth company, before moving on:
   1. Report your progress: how many companies you have read so far.
   2. Read this prompt, `Potential Growth Read Prompt.md`, in full with the **`Reader Script`** (at the end of this prompt), run as:
      `python3 - "AI Watchlist 2.0/Potential Growth Read Prompt.md" <chunk number> <<'PY'`
   3. Read `AI Sub-Sectors.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
      `python3 - "AI Sub-Sectors.md" <chunk number> <<'PY'`

### 4. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `potential_growth_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
Each section builds on the one before. The points under each section are things to keep in mind, not a complete list of what to cover.

- **Each read file,** with the heading copied from the first line of the sources file:
  ```
  # SYMBOL: Company Name

  ## Its AI growth opportunity

  ## The growth it's capturing now

  ## The growth still ahead
  ```
- **Its AI growth opportunity** (one to three paragraphs, up to 250 words): how much AI growth could reach the company, given the sub-sectors it is in and where it sits in them.
  - Take the growth from the Upside of each of its sub-sectors in `AI Sub-Sectors.md`, with the description above it as context.
  - The growth in a sub-sector does not reach every company in it evenly. Say whether what the company does in AI sits where the Upside says demand is growing.
- **The growth it's capturing now** (one to three paragraphs, up to 250 words): how much of its AI growth opportunity the company is already capturing in its sales.
  - Work out how much of the growth comes from AI by comparing what drives the growth in the current growth read with the company's AI businesses in the AI role read. Where the AI role read gives figures for the AI business that differ from the company's total growth, explain the difference and say which better reflects the AI business.
  - A company that sits where demand is growing and whose sales are growing fast is likely capturing that growth. A company whose sales are growing slowly may not be capturing it, or the growth may not have reached it yet.
- **The growth still ahead** (one to three paragraphs, up to 400 words): how much of its AI growth opportunity is still ahead of the company, beyond what it is already capturing.
  - **Size.** The same opportunity adds far more to a small company's growth than to a large one's, so weigh it against the company's sales (Sales TTM). Market cap is useful context alongside it, since it is how investors usually gauge a company's size, but judge the effect on growth against sales. The more of the business its AI role is, the more of the company's own growth depends on it.
  - **Whether today's growth can last.** Use what the current growth read shows about what drives the growth and how it is paid for. If it notes margins far above history, part of the growth may be temporary. If the growth is paid for with debt or new shares, it depends on that funding continuing. Where the filing passages show that a few customers account for a large share of sales, say how much of the growth depends on them.
  - **Growth already locked in.** Where the filing passages give backlog, remaining performance obligations, multiyear agreements or customer deposits, say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled or delayed.
  - **What it is building for the future.** The investment figures and the filing passages on investment show whether the company is building the capacity or products to capture the growth ahead.
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Favouring physical companies because their growth already shows.** In the physical sub-sectors, the buildout has been under way for several years, so a company that has captured none of it yet may be less likely to capture it later. Growth in the digital sub-sectors is often less visible today, but that does not necessarily mean it will come later or be smaller.
- **Excluding acquired revenue.** An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- **Treating missing passages as evidence against.** The searches find only the terms they list, and a company without SEC filings has no passages at all. Missing passages are missing information, not a sign that the company has no committed demand or investment.
- **Building on investment figures that don't fit together.** FMP's annual and quarterly capex, D&A and R&D do not always agree. Small gaps are normal; a sharp gap means one of the figures is wrong, so do not draw conclusions from it.
- **Judging the company's finances.** How the growth is paid for bears on whether it can last. Whether the finances are healthy is for a later step.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the input files and what you know about the company. Label any point from your own knowledge "(background knowledge)". Where an input read marks a point as background knowledge, keep the marking when you use it.
- Cite the evidence behind each statement, such as figures, customers, contracts and dates, in whatever form reads best. Choose the evidence that proves the point, not every figure available.
- Inferences are fine if they are reasonable, supported by the inputs and worded as inferences.
- Numbers worked out from the inputs are fine if you say how you got them. Do not put a figure on future growth that the inputs do not support.
- Write in complete sentences, without a summary rating or label.
- Do not assess the company's valuation or financial status. Later steps do that.
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Potential Growth Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter `AI Sub-Sectors.md`, the input reads or the sources files. Write only the read files and the done mark in `potential_growth_read_batches.md`.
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
