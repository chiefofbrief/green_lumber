# AI Role Read Prompt

**AI Role read** asks one question about each company: what does the company do today, and what is it well positioned to do, across the AI sub-sectors?

You describe each company; you do not judge it. Later steps decide which companies to keep, and how much they could grow, from your read alone, without the sources, so the read must be accurate, complete and grounded in evidence.

## Inputs
- **`ai_role_read_batches.md`:** the companies to read, one line per batch of up to 15, e.g. `Batch 7: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`AI Sub-Sectors.md`:** describes each AI sub-sector: what it is, the companies in it, and its upside and downsides.
- **`{SYMBOL}_ai_role_sources.md`:** one file per company, holding:
  - **Description:** what the company does, in its own profile.
  - **Revenue breakdown:** revenue by segment, product or market from its filings, with FMP's product figures as a check. It can be incomplete; its note says so.
  - **Filing passages:** passages from its latest annual report and 10-Q that matched AI-related searches, each tagged with the filing, the search and the terms matched. The Searches line says which searches ran. A company with no SEC filings in the last two years is flagged "No SEC filings".
  - **News:** AI-related articles from the last 13 weeks: title, source, date and a short excerpt.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `ai_role_read_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/5_ai_role_sources/ai_role_read_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read the AI sub-sectors
Read `AI Sub-Sectors.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Sub-Sectors.md" <chunk number> <<'PY'`

### 3. Read and write each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_ai_role_sources.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part2_confirmed_ai_companies/5_ai_role_sources/{SYMBOL}_ai_role_sources.md" <chunk number> <<'PY'`
2. Write **What it does in AI today** and **Its other businesses**, as defined in the **Output** section, from what the sources show.
3. Write **What it is well positioned to do in AI**, as defined in the **Output** section, resting each point on the evidence in the first two sections.
4. Save the read with the Write tool at `AI Watchlist 2.0/output/part2_confirmed_ai_companies/6_ai_role_read/{SYMBOL}_ai_role_read.md`, in the format shown in the **Output** section.
5. Move to the next company. Report your progress after every five companies.

### 4. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `ai_role_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
- **Each read file:**
  ```
  # SYMBOL: Company Name

  ## What it does in AI today

  ## Its other businesses

  ## What it is well positioned to do in AI
  ```
- **What it does in AI today** (one to two paragraphs, up to 300 words): how the company takes part in AI now, in either or both of two ways:
  - what it supplies to the AI sub-sectors: the products and services it sells into them, and its customers there;
  - the AI it builds and runs itself: its own models, its AI products and applications, and the data and technology behind them.

  For both: the investments it is making, how large this is and how fast it is growing where the figures show it, and management's AI plans and guidance, with their periods. If nothing shows in any source, say so plainly.
- **Its other businesses** (one paragraph, up to 150 words):
  - its main businesses other than those in What it does in AI today, how large they are and how fast they are growing, where the figures show it;
  - what they show about its capabilities: its core competencies, its technology, its intellectual property and other assets that are hard to replicate (for example, patents, proprietary data, licenses and permits, grid connections), and its distribution.

  Cover what shows what the company is good at, not every product.
- **What it is well positioned to do in AI** (one paragraph, up to 150 words):
  - what the company's AI work today and its capabilities set it up to do across the AI sub-sectors: the products, customers or markets within its reach;
  - each point rests on evidence in the first two sections, without repeating it.

  If that evidence gives no basis for a position, say so plainly rather than speculate.
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Blurring fact and inference.** What it does in AI today and Its other businesses report what the company does. What it might do belongs only in What it is well positioned to do in AI.
- **Saying the company does nothing in AI when the sources are silent.** The sources are limited: the filing passages hold only what the searches matched, and the news covers only 13 weeks. When they show no AI activity, say the sources show none, not that the company has none.
- **Reading "AI" narrowly.** A company's role in AI includes supplying any of the AI sub-sectors, such as power or cooling for data centers, not only AI software or chips. Use `AI Sub-Sectors.md` to see where its business fits.
- **Taking the revenue breakdown as the whole business when it is incomplete.** Say what share of total revenue it covers, and do not treat the rest as zero.
- **Giving a minor business as much space as a major one.** Something small gets a brief mention.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the sources and what you know about the company. Label any point from your own knowledge "(background knowledge)".
- Cite the evidence behind each statement, such as figures, products, customers and dates, in whatever form reads best. Choose the evidence that proves the point, not every figure available, and leave out detail that would not change what a reader concludes.
- Write in complete sentences, without a summary rating or label.
- Size your confidence to the evidence, especially in What it is well positioned to do in AI.
- Do not say whether the company should be kept or how attractive it is. Later steps decide that.
- You may name sub-sectors where the evidence ties the company to them.
- Where something is not in the sources, say it was not found in the sources, not that the company does not disclose it.
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/AI Role Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter `AI Sub-Sectors.md` or the sources files. Write only the read files and the done mark in `ai_role_read_batches.md`.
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
