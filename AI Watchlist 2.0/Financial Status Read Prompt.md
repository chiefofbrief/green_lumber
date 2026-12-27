# Financial Status Read Prompt

**Financial status read** asks one question about each company: can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?

The read answers it in three parts, each built on the one before: how much the company reinvests and whether its own cash pays for it; how dependable that cash is; and when the cash falls short, what fills the gap and whether it could hold up in a downturn. No single figure answers any part alone, and each one changes how the others should be read.

You describe each company; you do not judge it. Later steps build on your read, so it must be accurate and grounded in the evidence.

## Inputs
- **`financial_status_read_batches.md`:** the companies to read, one line per batch of up to 10, e.g. `Batch 7: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_financial_status_sources.md`:** the company's figures, annual and quarterly: sales and gross margin, cash generation, investment, the balance sheet and funding, and debt and runway. A legend explains every figure.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the batch
Read `financial_status_read_batches.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part4_financial_status_valuation/16_financial_status_sources/financial_status_read_batches.md" <chunk number> <<'PY'`

Do the first batch not marked done. If you were given a batch number, do that batch instead. Note the batch's symbols and the total number of batches. If you were not given a number and every batch is marked done, say so and stop.

### 2. Read and write each company
For each symbol in the batch, in order:
1. Read `{SYMBOL}_financial_status_sources.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
   `python3 - "AI Watchlist 2.0/output/part4_financial_status_valuation/16_financial_status_sources/{SYMBOL}_financial_status_sources.md" <chunk number> <<'PY'`
2. Write **How much it reinvests, and whether its own cash pays for it**, **How dependable that cash is** and **What fills the gap, and whether it could hold up in a downturn**, as defined in the **Output** section.
3. Save the read with the Write tool at `AI Watchlist 2.0/output/part4_financial_status_valuation/17_financial_status_read/{SYMBOL}_financial_status_read.md`, in the format shown in the **Output** section.
4. Move to the next company.

### 3. Mark the batch done
After the last company's read is saved, use the Edit tool to make the batch's line in `financial_status_read_batches.md` end with ` — done`. Change nothing else in the file.

## Output
The read answers the question ***Can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?*** in three sections, each built on the one before.

- **Each read file,** with the heading copied from the first line of the sources file:
  ```
  # SYMBOL: Company Name

  ## How much it reinvests, and whether its own cash pays for it

  ## How dependable that cash is

  ## What fills the gap, and whether it could hold up in a downturn
  ```
- **How much it reinvests, and whether its own cash pays for it** (one to two paragraphs, up to 200 words):
  - **Start with whether operations generate cash.** OCF margin is the cash the business generates from operations as a share of sales. It is harder to dress up than earnings: a company can flatter its profits with accounting choices, but not its cash. Negative OCF means the business itself is consuming cash and has to be funded from cash on hand, new debt or new shares.
  - **Then see how much of it goes back into the business.** FCF margin is what remains after capital spending, so the gap between OCF and FCF is how much the company is reinvesting in equipment, facilities and capacity. Heavy investment funded by strong operating cash is very different from operating cash burn: a company with strong OCF and negative FCF is choosing to invest from a position of strength, while a company with negative OCF has no such choice. Capital intensity differs by industry. A manufacturer or infrastructure company has to spend more on equipment to grow than a software company, so a thin FCF margin is not weakness on its own if OCF is healthy. The gap shows capital spending only. Spending on research and development is already taken out of OCF, and acquisitions do not appear in it, so a small gap does not mean a company is not investing.
  - **Then see whether it is investing to grow or to maintain.** CapEx/D&A compares capital spending with depreciation. Below 1.0x, the company is spending less than its assets are depreciating: either an asset-light business model or underinvestment that will eventually impair competitiveness. Around 1.0x is maintenance mode, replacing assets roughly as they wear out. Above 1.5x is active growth investment beyond replacement: acceptable, even desirable, if returns on that investment are strong, and concerning if sustained high capital spending isn't translating into revenue or margin growth. Large acquisitions raise D&A through the amortization of acquired intangibles, which makes the ratio appear artificially low; capital spending as a share of sales is then the cleaner measure.
  - **Then see how much of that cash is real.** Stock-based compensation pays employees in shares instead of cash, so it is a real cost that OCF and FCF do not show: it is added back to operating cash flow. SBC as a share of sales is how much of the cash flow depends on paying people in stock. Where it is large compared with FCF, FCF minus SBC is a truer measure of what the business generates for its owners, and it may be small or negative even when FCF looks strong. A company can keep its share count flat by spending cash on buybacks to offset the dilution, in which case the dilution does not show in the share count but the cash is still spent.
- **How dependable that cash is** (one to two paragraphs, up to 200 words):
  - **Check whether it is consistent.** The last five fiscal years of FCF margin show whether today's figure is typical, improving, or an unusual year. Steady positive FCF is the sign of a self-funding business. A single year can be distorted by a one-off, such as a large settlement or a termination fee received, so read the history as a pattern. Fewer than five years usually means a recent listing.
  - **Then ask whether today's cash flow rests on temporary margins.** Gross margin vs 5-yr low shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. Where fewer than five years are available, the figure says how many it covers. If it is far above, part of today's cash flow may come from conditions that will not last, such as a shortage, or from a lasting change in the business. Where it looks temporary, ask whether the company could still afford its current level of investment once margins fall back. The five-year low may itself have been an unusual year, abnormally low or high, so check today's margin against the longer gross margin history, which goes back about ten years. A negative figure means margins are below every recent yearly level, so today's cash flow may understate what the business normally generates.
  - **Then ask whether today's cash flow rests on customer prepayments.** If deferred revenue has risen sharply over the year, part of today's operating cash may be customers paying in advance. For a business that sells equipment or builds projects, these prepayments can reverse as the orders are delivered, so today's cash flow may overstate what is normal. At the same time, prepayments are customers' money funding the company, and a sharp rise shows customers committing before delivery. For a software or subscription business, deferred revenue grows normally as it bills customers in advance, and a rise is not a warning sign. Deferred revenue can be missing or wrong in the figures; where it looks wrong, say so.
- **What fills the gap, and whether it could hold up in a downturn** (one to two paragraphs, up to 300 words):
  - **See whether the gap is filled by issuing stock.** Share change is the change in shares outstanding over the year. A clear rise while cash flow is weak suggests the company is funding itself by selling shares. A rise while cash flow is strong more likely comes from stock compensation, which the SBC figure shows, or an acquisition paid in stock. A large jump around an IPO in the past year reflects the listing, not ongoing dilution. A fall means buybacks.
  - **See whether acquisitions explain a change in debt or shares.** Where the figures show spending on acquisitions, say how much and how it was paid for: from cash, with new debt, or with new shares. This often explains a jump in debt or share count.
  - **Then judge whether it could carry its debt in a downturn.** Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. These are rough guides: how much debt is usual depends on the kind of business, and one whose cash is very steady can carry more debt than one whose cash swings. Total debt includes lease liabilities, so a company with large leases can show debt without having borrowed. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. Net debt counts cash and short-term investments together, and the figures show each separately. Short-term investments are usually bonds and bills that can be turned into cash quickly, but they can include stakes in public companies, whose value can swing. Where they are large, look at how much of the cushion is cash and how much is short-term investments. Debt matters more in a downturn, because the payments continue while revenue falls.
  - **When OCF is negative, the cash on hand, and how long it would last, become the question.** Debt / OCF cannot be calculated then. Cash runway is how many years cash and short-term investments would cover the current rate of free cash outflow, where FCF is negative; where FCF is positive it shows n/a. A short runway means the company will need to raise money or slow its investment. For a company investing heavily from strong OCF, raising money is usually a choice rather than a strain; for one with negative OCF, it is a dependence. It assumes the last four quarters' cash outflow continues, which can change quickly in a fast-growing company, and it leaves out credit lines the company has not drawn, so treat it as a rough guide.
- **In your reply:** the batch number out of the total, the companies read, the files written, and the next batch.

## Common mistakes to avoid
- **Judging financial status on the company's size rather than its figures.**
- **Treating a low gross margin as weakness.** A low gross margin reflects the business model, so it is not a reason to mark a company down.
- **Missing acquisitions not paid in cash.** The acquisition figures show only the cash paid at closing, so a deal paid any other way, such as in shares, by taking on debt or with later payments, can be missed. A jump in sales with no matching acquisition spending may be one; a jump in the share count at the same time points to a deal paid in shares.
- **Building on figures that don't fit together.** The figures come from FMP, and some are missing (n/a) or inconsistent. FMP's annual and quarterly figures, such as capex, D&A and SBC, do not always agree: small gaps are normal, but a sharp gap means one of the figures is wrong. Say so, and do not draw conclusions from them.
- **Reading the later companies less carefully than the early ones.**

## Rules
- Write each read from the input files and what you know about the company. Label any point from your own knowledge "(background knowledge)".
- Cite the figures behind each statement, in whatever form reads best. Choose the figures that prove the point, not every figure available.
- Inferences are fine if they are supported by the inputs and worded as inferences. Numbers worked out from the inputs are fine if you say how you got them.
- Write in complete sentences, without a summary rating or label.
- Do not compare the company with others.
- Use only the files this prompt names. Do not look anything up.
- Never alter the input files. Write only the read files and the done mark in `financial_status_read_batches.md`.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Financial Status Read Prompt.md`, in full, then every document it tells you to read, before doing anything else.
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
