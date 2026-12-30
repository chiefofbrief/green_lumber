# Deal Facts Prompt

**Deal facts** records, for each company with deal filings, the facts of every merger, acquisition, sale or spin-off it has agreed. A script then uses these facts to set aside the companies being acquired or merged, or making a deal of at least a third of their own value.

You record facts only. You do not decide which companies are set aside.

## Inputs
- **`deal_sources_summary.csv`:** every investable AI company, one row each. The companies to read have `yes` in the `to_read` column: those with deal filings, and those with no SEC filings (`no` in the `sec_filings` column).
- **`{SYMBOL}_deal_sources.md`:** one file per company with deal filings. A header gives the company's value, its latest quarter end and the dates searched. Then **Deal filings** lists its merger proxies, tender offer filings, 425s, S-4s and F-4s, with who filed each and which company it is about. Then **Passages with deal language** quotes its 8-Ks and 6-Ks where they mention a merger, an acquisition, a sale or a spin-off. Each filing has its link.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Read one file at a time. Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

## Steps

### 1. Find the companies to read
Read `deal_sources_summary.csv` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part5_priority/deal_sources/deal_sources_summary.csv" <chunk number> <<'PY'`

Note every company with `yes` in `to_read`, in the order listed, and whether it has SEC filings.

If `AI Watchlist 2.0/output/part5_priority/deal_facts/deal_facts.md` already exists, read it in full the same way. Skip every company that already has a row in it, and carry on from the first that doesn't.

### 2. Record each company's deals
For each company to read, in order:
1. **If it has SEC filings,** read its `{SYMBOL}_deal_sources.md` in full with the **`Reader Script`**, run as:
   `python3 - "AI Watchlist 2.0/output/part5_priority/deal_sources/{SYMBOL}_deal_sources.md" <chunk number> <<'PY'`
   **If it has no SEC filings,** search the web for any merger, acquisition, sale or spin-off it agreed in the last 18 months.
2. Identify every deal (see **What counts as a deal**). For each one, find the facts in the **Output** section. Where the file doesn't give a deal's value or its current status, open the filing links in the file, then search the web if you still need to.
3. Add the company's rows to `deal_facts.md` (see **Output**): with the Write tool if the file doesn't exist yet, otherwise with the Edit tool, adding the rows at the end of the table. Change no existing row.
4. Move to the next company.

## What counts as a deal
- **A deal:** a signed, definitive agreement in which the company:
  - is acquired, or merges with or into another company, including a merger of equals; or a tender offer for its shares that its board has recommended;
  - buys another company or business, or merges another into itself;
  - sells or spins off one of its businesses.
- **Not a deal:** rumours, talks, strategic reviews, non-binding offers, and bids its board hasn't recommended. Also: buybacks, including tender offers for its own shares; loans, credit agreements and note offerings; supply, licensing and partnership agreements; purchases of equipment or property; and minority stakes, investments and warrants that don't give control of a business.
- **One deal, one row.** Amendments, proxies, 425s and closing announcements are the same deal, not new ones.

## Output
- **`deal_facts.md`,** at `AI Watchlist 2.0/output/part5_priority/deal_facts/deal_facts.md`, is one table. Write the header once, when you create the file:
  ```
  # Deal facts

  | Symbol | Role | Counterparty | Status | Signed | Completed | Deal value ($M) | Value source | Note |
  |---|---|---|---|---|---|---|---|---|
  ```
- **One row per deal.** A company with no deal gets one row with Role `none`, so every company read has at least one row.
  - **Symbol:** the company's symbol.
  - **Role:** the company's part in the deal, one of:
    - `being acquired or merged`: it is being bought, or merged with or into another company.
    - `buying or merging`: it is buying another company or business, or merging one into itself.
    - `selling or spinning off`: it is selling or spinning off one of its businesses.
    - `none`: it has no deal.
  - **Counterparty:** the other company, or the business bought or sold. Blank for `none`.
  - **Status:** `pending`, `completed` or `called off`. Blank for `none`.
  - **Signed** and **Completed:** dates as `YYYY-MM-DD`. Leave Completed blank unless the deal has completed. If only the month is known, use its last day, and say so in Note.
  - **Deal value ($M):** the value announced at signing, in millions of US dollars, as a plain number, e.g. `6750`. If none was announced, the market value of the business being bought, sold or merged, and say so in Value source. Convert another currency at the rate on the day it was announced. Blank for `none`, or if no value can be found; then say why in Note.
  - **Value source:** where the value comes from, e.g. `8-K 2026-12-21` or the article's site and date.
  - **Note:** one sentence: for a deal, anything that affects its facts, such as an earnout or a pending regulatory review; for `none`, what the flagged filings were instead, e.g. `credit agreement and a buyback`.
- **In your reply:** the number of companies read, the number of deals by Role and Status, and any company whose facts you couldn't confirm.

## Common mistakes to avoid
- **Getting the roles backwards.** In a 425, the company named as Filed by is usually the buyer, and the Subject company the one being bought. Check against the agreement's own words: "X will acquire Y".
- **Treating a buyback as a takeover.** A tender offer the company makes for its own shares is a buyback.
- **Recording one deal twice,** once from its announcement and again from a later filing about it.
- **Reporting a completed deal as pending.** Check the later filings for the closing.

## Rules
- Use only the files this prompt names, the filings they link to, and the web where the steps say so.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/Deal Facts Prompt.md`, in full, then `deal_facts.md`, before doing anything else. Carry on from the first company without a row.
- Never alter the source files. Write only `deal_facts.md`.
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
