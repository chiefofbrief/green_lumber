# Prompt Edits: Before and After

Every change on the working branch, compared with main, file by file. Prompt and README changes show the original passage and the new one, under the read and section they're in; script changes show the code diff. `Prompt Review Working.md` says which decision each change comes from. Regenerated after each round of changes. Delete this file when the review is done.

Files changed:

- `AI Watchlist/Refresh Prompts.md`
- `AI Watchlist/Prioritization Prompt.md`
- `AI Deep Dive/Deep Dive Prompts.md`
- `AI Deep Dive/AI Data Extraction Prompt.md`
- `AI Watchlist/AI Watchlist README.md`
- `scripts/docs/Stock Scripts Documentation.md`
- `AI Watchlist/scripts/watchlist_filings.py`
- `AI Watchlist/scripts/watchlist_numbers.py`
- `AI Watchlist/scripts/watchlist_refresh.py`
- `scripts/stock scripts/numbers.py`
- `AI Deep Dive/AI Deep Dive README.md`
- `AI Watchlist/AI Watchlist Shared Instructions.md`

## AI Watchlist/Refresh Prompts.md

### Change 1: top of file

**Before:**

````text
The prompts for refreshing a company's reads, in the order they run; `AI Watchlist README.md` says which prompts to run for each kind of refresh. Every read is written into the company's row in that read's table in `AI Watchlist/scratch/`, with paragraphs separated by `<br><br>`; never edit `Full Profiles.md` directly.
````

**After:**

````text
The prompts for refreshing a company's reads, in the order they run; `AI Watchlist README.md` says which prompts to run for each kind of refresh. Every read follows `AI Watchlist Shared Instructions.md`, which also says how each read is written into its table.
````

### Change 2: News

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 3: News > Rules

**Before:**

````text
- Write in complete sentences.
````

**After:**

*(deleted)*

### Change 4: News > Rules

**Before:**

````text
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

### Change 5: AI Role

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 6: AI Role

**Before:**

````text
- **Sub-sectors:** the sub-sectors from `AI Sub-Sectors.md` the company belongs to, as a plain comma-separated list using these names: networking, power, electrical, wafers, cooling, data, trust, runtime, processors, racks, memory, tools. Start from the current sub-sectors, then add, drop or keep each based on the description and the news. No tiers. If none fit, write "none".
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Do not comment on what the inputs leave out.
````

**After:**

````text
- **Sub-sectors:** the sub-sectors from `AI Sub-Sectors.md` the company belongs to, as a plain comma-separated list using these names: networking, power, electrical, wafers, cooling, data, trust, runtime, processors, racks, memory, tools. Start from the current sub-sectors, then add, drop or keep each based on what the company sells, as the description, the filing passages and the news show it, not on how often it mentions AI. No tiers. If none fit, write "none".
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Where the inputs show businesses outside AI, say what they are and how large they are. Where News AI or the filing passages report management's guidance, say what it is and over what period. Do not comment on what the inputs leave out.

### Common mistakes to avoid
- Taking Revenue by segment as the whole business when it is marked incomplete. Take the full segment breakdown from the filing passages. Where they don't give it, the note says what share of total revenue the listed segments cover; say so, and do not treat the missing part as zero.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.
````

### Change 7: AI Role > Rules

**Before:**

````text
- Where the inputs are thin or conflict, say so.
- Write in complete sentences.
````

**After:**

*(deleted)*

### Change 8: AI Role > Rules

**Before:**

````text
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

### Change 9: Current growth

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 10: Current growth

**Before:**

````text
- **Gross margin vs 5-yr low:** how far gross margin, what the company keeps from each sale after the direct cost of making it, is above its lowest annual level of the last five years, in percentage points. The current gross margin is the last four quarters (TTM); a negative figure means it is below every yearly level of the last five years. A gap far above history may mean part of the growth is coming from higher prices rather than more volume, and that it may be temporary if prices fall back. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof.
````

**After:**

````text
- **Gross margin vs 5-yr low:** how far gross margin, what the company keeps from each sale after the direct cost of making it, is above its lowest annual level of the last five years, in percentage points. Where fewer than five years are available, the figure says how many it covers. The current gross margin is the last four quarters (TTM); a negative figure means it is below every yearly level of the last five years. A gap far above history may mean part of the growth is coming from higher prices rather than more volume, and that it may be temporary if prices fall back. The five-year low may itself have been an unusual year, abnormally low or high, so check today's margin against the longer history in the full statements, which go back about ten years.
````

### Change 11: Current growth

**Before:**

*(nothing: new text added)*

**After:**

````text
Where the full statements show that part of the growth comes from an acquisition, or from an easy comparison with a weak period a year earlier, say so.
````

### Change 12: Current growth > Common mistakes to avoid

**Before:**

````text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
````

**After:**

````text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
````

### Change 13: Current growth > Rules

**Before:**

````text
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
- A dash means the figure is not available, not zero. For the gross margin gap it usually means fewer than five years of data. Say so where it matters.
- Write in complete sentences.
````

**After:**

````text
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent; one quarter is a signal, not a trend. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
````

### Change 14: Current growth > Rules

**Before:**

````text
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

### Change 15: Potential growth

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 16: Potential growth

**Before:**

````text
The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled.
````

**After:**

````text
The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled or delayed. Where AI Role or the filing passages report management's guidance, say what it is and over what period.
````

### Change 17: Potential growth > Common mistakes to avoid

**Before:**

````text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. For a lower-profile company, no AI story in the news is missing information.
````

**After:**

````text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information.
````

### Change 18: Potential growth > Rules

**Before:**

````text
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
````

**After:**

````text
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'. Where an input read marks a point as background knowledge, keep the marking when you use it.
````

### Change 19: Potential growth > Rules

**Before:**

````text
- A dash means the figure is not available, not zero.
- Write in complete sentences, without a summary rating or label.
````

**After:**

*(deleted)*

### Change 20: Potential growth > Rules

**Before:**

````text
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

### Change 21: Financial status

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 22: Financial status

**Before:**

*(nothing: new text added)*

**After:**

````text
- **Then see whether it is investing to grow or to maintain.** CapEx/D&A compares capital spending with depreciation, and is displayed as a percentage (150% means 1.5x). Below 1.0x, the company is spending less than its assets are depreciating: either an asset-light business model or underinvestment that will eventually impair competitiveness. Around 1.0x is maintenance mode, replacing assets roughly as they wear out. Above 1.5x is active growth investment beyond replacement: acceptable, even desirable, if returns on that investment are strong, and concerning if sustained high capital spending isn't translating into revenue or margin growth. Large acquisitions raise D&A through the amortization of acquired intangibles, which makes the ratio appear artificially low; capital spending as a share of sales is then the cleaner measure.
````

### Change 23: Financial status

**Before:**

````text
- **Then ask whether today's cash flow rests on temporary margins.** Gross margin vs 5-yr low shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. If it is far above, part of today's cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back. Ask whether it could still afford its current level of investment then. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. A negative figure means margins are below every recent yearly level.
- **Then ask whether today's cash flow rests on customer prepayments.** If deferred revenue on the balance sheet has risen sharply over the year, part of today's operating cash may be customers paying in advance. For a business that sells equipment or builds projects, these prepayments can reverse as the orders are delivered, so today's cash flow may overstate what is normal. For a software or subscription business, deferred revenue grows normally as it bills customers in advance, and a rise is not a warning sign.
````

**After:**

````text
- **Then ask whether today's cash flow rests on temporary margins.** Gross margin vs 5-yr low shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. Where fewer than five years are available, the figure says how many it covers. If it is far above, part of today's cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back. Ask whether it could still afford its current level of investment then. The five-year low may itself have been an unusual year, abnormally low or high, so check today's margin against the longer history in the full statements, which go back about ten years. A negative figure means margins are below every recent yearly level.
- **Then ask whether today's cash flow rests on customer prepayments.** If deferred revenue on the balance sheet has risen sharply over the year, part of today's operating cash may be customers paying in advance. For a business that sells equipment or builds projects, these prepayments can reverse as the orders are delivered, so today's cash flow may overstate what is normal. For a software or subscription business, deferred revenue grows normally as it bills customers in advance, and a rise is not a warning sign. Deferred revenue in the full statements can be missing or wrong, so customer deposits or advance payments in the filing passages are worth checking too.
````

### Change 24: Financial status

**Before:**

````text
- **Then judge whether it could carry its debt in a downturn.** Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. Debt matters more in a downturn, because the payments continue while revenue falls. When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question. Where the filing passages show that a few customers account for a large share of sales, say how losing one would affect cash flow and the ability to carry the debt.
````

**After:**

````text
- **Then judge whether it could carry its debt in a downturn.** Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. Net debt counts cash and short-term investments together, and the figure shows each separately. Short-term investments are usually bonds and bills that can be turned into cash quickly, but they can include stakes in public companies, whose value can swing. Where they are large, look at how much of the cushion is cash and how much is short-term investments. Debt matters more in a downturn, because the payments continue while revenue falls. When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question. Cash runway is how many years cash and short-term investments would cover the current rate of free cash outflow, where FCF is negative; where FCF is positive it shows n/a. A short runway means the company will need to raise money or slow its investment. For a company investing heavily from strong OCF, raising money is usually a choice rather than a strain; for one with negative OCF, it is a dependence. It assumes the last four quarters' cash outflow continues, which can change quickly in a fast-growing company, and it leaves out credit lines the company has not drawn, so treat it as a rough guide. Where the filing passages show that a few customers account for a large share of sales, say how losing one would affect cash flow and the ability to carry the debt.
````

### Change 25: Financial status > Inputs

**Before:**

````text
- The company's row in `AI Watchlist/scratch/Financial status.md`: OCF margin (TTM), FCF margin (TTM), Capex (% of sales, TTM), SBC (% of sales, TTM), FCF margin (last 5 FY), Share count change (YoY), Debt / OCF, Net debt or net cash, Gross margin vs 5-yr low. `AI Watchlist/scratch/{SYMBOL}_numbers.md` says how each is calculated.
````

**After:**

````text
- The company's row in `AI Watchlist/scratch/Financial status.md`: OCF margin (TTM), FCF margin (TTM), Capex (% of sales, TTM), CapEx / D&A, SBC (% of sales, TTM), FCF margin (last 5 FY), Share count change (YoY), Debt / OCF, Net debt or net cash, Cash runway, Gross margin vs 5-yr low. `AI Watchlist/scratch/{SYMBOL}_numbers.md` says how each is calculated.
````

### Change 26: Financial status > Rules

**Before:**

````text
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
- A dash means the figure is not available, not zero.
````

**After:**

*(deleted)*

### Change 27: Financial status > Rules

**Before:**

````text
- Net debt or net cash is in the company's reporting currency, shown in brackets; do not convert it.
- Write in complete sentences, without a summary rating or label.
````

**After:**

````text
- Net debt or net cash is in the company's reporting currency, shown in brackets with the split between cash and short-term investments; do not convert it.
````

### Change 28: Financial status > Rules

**Before:**

````text
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

### Change 29: Valuation

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 30: Valuation

**Before:**

````text
**Start with what the market is paying.** EV/sales and P/E show how much investors pay for each dollar of sales and of earnings. EV/sales leads, because every company has it. P/E is blank when net income is zero or negative, and can be very high when earnings are thin or a company has only just turned profitable, so use it alongside EV/sales where earnings are meaningful. P/E uses reported (GAAP) net income over the last four quarters, so acquisition costs or one-off charges can push it up. On their own, the multiples only describe the price. What matters is what that price is buying.
````

**After:**

````text
**Start with what the market is paying.** EV/sales and P/E show how much investors pay for each dollar of sales and of earnings. EV/sales leads, because every company has it. P/E is blank when net income is zero or negative, and can be very high when earnings are thin or a company has only just turned profitable, so use it alongside EV/sales where earnings are meaningful. P/E is the market cap over the last four quarters' reported (GAAP) net income, both in US dollars, so acquisition costs or one-off charges can push it up. On their own, the multiples only describe the price. What matters is what that price is buying.
````

### Change 31: Valuation

**Before:**

````text
**Then set the price against the growth.** The Potential growth read says how much growth is expected and how much is still ahead. A high multiple can be justified when exceptional growth is still ahead. The same multiple for growth that is modest or already fully visible means much of it is already priced in. Extreme multiples leave little room for a shortfall, even when growth is strong.
````

**After:**

````text
**Then set the price against the growth.** The Potential growth read says how much growth is expected and how much is still ahead. A high multiple can be justified when exceptional growth is still ahead. When the growth is modest, or is already showing in sales with little more ahead, the same multiple means the price already counts most of that growth. Extreme multiples leave little room for a shortfall, even when growth is strong.
````

### Change 32: Valuation

**Before:**

````text
**Then check whether today's margins flatter the multiples.** They are measured at current margins. Gross margin vs 5-yr low shows how far the last four quarters' gross margin is above its lowest yearly level of the last five years. A negative figure means the last four quarters are below every yearly level of the last five years, so margins are not flattering the multiples. If it is far above, the multiples look cheaper than they would at normal margins, so ask what the price implies if margins fall back. A low P/E may mean the market is already pricing that fall.
````

**After:**

````text
**Then check whether today's margins make the multiples misleading.** The multiples are measured at today's margins, so where margins are far from their usual level, the multiples can mislead: well above it, they look cheaper than they would at normal margins; well below it, more expensive. Gross margin vs 5-yr low shows how far the last four quarters' gross margin is above its lowest yearly level of the last five years; a negative figure means it is below all of them. Where fewer than five years are available, the figure says how many it covers. The five-year low may itself have been an unusual year, abnormally low or high, so check today's margin against the longer history in the full statements, which go back about ten years.
````

### Change 33: Valuation

**Before:**

````text
**Then look at how the market got here.** The 1-year price change and the distance from the 52-week high show how far the price has already moved, and News Sentiment shows why. Read together with the growth, they show whether a move reflects mood or a real change in the business:
````

**After:**

````text
**Then look at how the market got here.** The 1-year price change and the distance from the 52-week high show how far the price has already moved, and News Sentiment gives the market's explanation, which is not necessarily the cause. Read together with the growth, they show whether a move reflects mood or a real change in the business:
````

### Change 34: Valuation > Common mistakes to avoid

**Before:**

````text
- Judging a multiple without regard to the kind of business. Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other.
````

**After:**

````text
- Judging a multiple without regard to the kind of business. A multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.
````

### Change 35: Valuation > Rules

**Before:**

````text
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
````

**After:**

````text
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'. Where an input read marks a point as background knowledge, keep the marking when you use it.
````

### Change 36: Valuation > Rules

**Before:**

````text
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
- A dash means the figure is not available, not zero.
````

**After:**

*(deleted)*

### Change 37: Valuation > Rules

**Before:**

````text
- Write in complete sentences, without a summary rating or label.
````

**After:**

*(deleted)*

### Change 38: Valuation > Rules

**Before:**

````text
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

### Change 39: Overall case

**Before:**

*(nothing: new text added)*

**After:**

````text
Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script.
````

### Change 40: Overall case

**Before:**

````text
Read the three together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
````

**After:**

*(deleted)*

### Change 41: Overall case > Considerations

**Before:**

*(nothing: new text added)*

**After:**

````text
### Considerations
- Read Potential growth, Valuation and Financial status together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
- Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.
````

### Change 42: Overall case > Common mistakes to avoid

**Before:**

````text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
````

**After:**

````text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
````

### Change 43: Overall case > Common mistakes to avoid

**Before:**

*(nothing: new text added)*

**After:**

````text
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.
````

### Change 44: Overall case > Rules

**Before:**

````text
- Write in complete sentences.
- Do not compare the company with others.
- Do not use the `|` character in a cell.
````

**After:**

*(deleted)*

## AI Watchlist/Prioritization Prompt.md

### Change 1: Prioritization > Reading files

**Before:**

*(nothing: new text added)*

**After:**

````text
### Reading files
- Read `AI Watchlist/Full Profiles.md`, and any other file you read, through the reader script below. Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep`, or `ls` on any file you read. The reader prints one numbered chunk of a file at a time, and every line carries its real line number. A batch of 10 companies can span more than one chunk.
- Run the script exactly as written, as a single inline command, every time. Paste it into the command itself. Do not save it to a file (including `/tmp`), do not run a saved copy from an earlier run, and do not edit it. The only things you supply are the file path and the chunk number.
- Run it as `python3 - "<path>" <chunk number> <<'PY'`, starting at chunk 1 and continuing in sequence. Each chunk’s header says which chunk it is and how many there are in total. Never assume a chunk’s contents or skip ahead; read every chunk through the last one, the one marked “end of file.” Truncation is not allowed.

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
````

### Change 2: Prioritization > Common mistakes to avoid

**Before:**

````text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
````

**After:**

````text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
````

### Change 3: Prioritization > Common mistakes to avoid

**Before:**

````text
- Treating a multiple as high or low without regard to the kind of business. Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other.
````

**After:**

````text
- Judging a multiple without regard to the kind of business. A multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.
````

### Change 4: Prioritization > Rules

**Before:**

````text
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
````

**After:**

````text
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'. Where a read marks a point as background knowledge, keep the marking when you use it.
````

## AI Deep Dive/Deep Dive Prompts.md

### Change 1: AI role > Common mistakes to avoid

**Before:**

````text
- Treating thin coverage as evidence against. For a lower-profile company, no AI story in the news is missing information.
- Taking the segment table in the data summary as complete when it is marked incomplete. Take the full segment breakdown from the 10-K and 10-Q passages in the extracts.
````

**After:**

````text
- Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information.
- Taking the segment table in the data summary as complete when it is marked incomplete. Take the full segment breakdown from the 10-K and 10-Q passages in the extracts. Where they don’t give it, say what share of total revenue the listed segments cover, and do not treat the missing part as zero.
````

### Change 2: Growth > Considerations

**Before:**

````text
- The five-year low in gross margin can be an unusually weak year, so treat a large gap above it as a possible sign, not proof. The full statements, which go back about ten years, are available for reference.
````

**After:**

````text
- Where fewer than five years are available, the gross margin’s five-year low says how many it covers. The five-year low in gross margin may itself have been an unusual year, abnormally low or high, so check today’s margin against the longer history in the full statements, which go back about ten years.
````

### Change 3: Growth > Common mistakes to avoid

**Before:**

````text
- Treating thin coverage as evidence against. For a lower-profile company, no AI story in the news is missing information.
````

**After:**

````text
- Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information.
````

### Change 4: Financial status > Considerations

**Before:**

````text
- The gross margin’s Δ vs Trough in Key Metrics shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. If it is far above, part of today’s cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back; what matters then is whether it could still afford its current level of investment. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, are available for reference. A negative figure means margins are below every recent yearly level.
````

**After:**

````text
- The gross margin’s Δ vs Trough in Key Metrics shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. Where fewer than five years are available, the figure says how many it covers. If it is far above, part of today’s cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back; what matters then is whether it could still afford its current level of investment. The five-year low may itself have been an unusual year, abnormally low or high, so check today’s margin against the longer history in the full statements, which go back about ten years. A negative figure means margins are below every recent yearly level.
````

### Change 5: Financial status > Considerations

**Before:**

````text
- Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. When OCF is negative, Debt / OCF shows a negative figure that has no meaning, so the cash on hand, and how long it would last, become the question.
````

**After:**

````text
- Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question.
- Cash Runway in Key Metrics is how many years cash and short-term investments would cover the current rate of free cash outflow, where FCF is negative; where FCF is positive it shows n/a. A short runway means the company will need to raise money or slow its investment. For a company investing heavily from strong OCF, raising money is usually a choice rather than a strain; for one with negative OCF, it is a dependence. It assumes the last four quarters’ cash outflow continues, which can change quickly in a fast-growing company, and it leaves out credit lines the company has not drawn, so treat it as a rough guide.
- Net debt counts cash and short-term investments together, and the detailed financials show each separately. Short-term investments are usually bonds and bills that can be turned into cash quickly, but they can include stakes in public companies, whose value can swing. Where they are large, look at how much of the cushion is cash and how much is short-term investments.
````

### Change 6: Financial status > Considerations

**Before:**

````text
- The data summary marks every amount with a dollar sign, but the amounts are in the company’s reporting currency, which the full statements name (reportedCurrency). For a company that does not report in US dollars, read them in that currency and do not convert them.
````

**After:**

````text
- Amounts from the financial statements are in the company’s reporting currency, shown by its currency code (for example, 39.47B EUR) where it is not US dollars; do not convert them.
````

### Change 7: Valuation > Questions

**Before:**

````text
   - If the company's margins are far above its own history, what would its multiples be if margins fell back to normal?
````

**After:**

````text
   - If the company's margins are far from their usual level, based on its own history, what would its multiples be at normal margins?
````

### Change 8: Valuation > Considerations

**Before:**

````text
- The data summary shows two P/Es. GAAP P/E is the price over the last four quarters’ reported earnings per share, so acquisition costs or one-off charges can push it up. Adjusted P/E is the price over the last four quarters’ adjusted earnings per share, the figure the company reports against analysts’ estimates, which leaves out items the company chooses to exclude. Either can be the higher.
````

**After:**

````text
- The data summary shows two P/Es. GAAP P/E is the market cap over the last four quarters’ reported net income, both in US dollars, so acquisition costs or one-off charges can push it up. Adjusted P/E is the price over the last four quarters’ adjusted earnings per share, the figure the company reports against analysts’ estimates, which leaves out items the company chooses to exclude. Either can be the higher.
  - OCF / Net Income in the detailed financials checks the earnings behind GAAP P/E. Below 0.8, earnings run well ahead of cash, so the P/E looks cheaper than the business is; above 1.1, costs that use no cash, such as depreciation, may be holding earnings down, so it looks more expensive.
````

### Change 9: Valuation > Considerations

**Before:**

````text
- The multiples are measured at current margins, so where margins are far above their usual level, the multiples look cheaper than they would at normal margins. The gross margin’s Δ vs Trough in Key Metrics shows how the last four quarters compare with the lowest year of the last five. Where the gap is large, the full statements show whether that year was unusually weak.
````

**After:**

````text
- The multiples are measured at today’s margins, so where margins are far from their usual level, the multiples can mislead: well above it, they look cheaper than they would at normal margins; well below it, more expensive. The gross margin’s Δ vs Trough in Key Metrics shows how far the last four quarters’ gross margin is above its lowest yearly level of the last five years; a negative figure means it is below all of them. Where fewer than five years are available, the figure says how many it covers. The five-year low may itself have been an unusual year, abnormally low or high, so check today’s margin against the longer history in the full statements, which go back about ten years.
````

### Change 10: Wrap-up > Considerations

**Before:**

*(nothing: new text added)*

**After:**

````text
- Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the answers suggest; or growth not yet visible that the answers give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.
````

### Change 11: Wrap-up > Common mistakes to avoid

**Before:**

*(nothing: new text added)*

**After:**

````text
### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. The answers draw on three months of news, which covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information; judge it on growth, price and staying power.
- Holding concentration against a company. A small company growing fast usually depends on one product or a few customers; that is how it grows. It is a risk the price should compensate for, not a reason to hold it back.
- Marking a company down for stock pay alone. Stock pay is a real cost to set against the growth; it decides the verdict only when it overwhelms free cash flow and the growth does not cover it.
- Marking a company down for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.
- Taking the timelines and growth claims you read at face value. New technology attracts optimism, and companies, news, and analysts tend to run ahead of what has actually been built. Treat them as optimistic until the numbers back them.
````

## AI Deep Dive/AI Data Extraction Prompt.md

### Change 1: Scripts > Stage script (Step 1)

**Before:**

````text
("6. Shortage, Pricing, and Backlog", r"(shortages?|lead times?|supply constraints?).{0,100}(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent)|(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent).{0,100}(shortages?|lead times?|supply constraints?)|sold out|on allocation|extended lead times?|supply[- ]constrained|capacity constrained|non-cancel(l)?able|price (increases?|decreases?)|pricing (power|actions?)|backlog|remaining performance obligations?|\bRPO\b|book-to-bill|design wins?|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?", 400),
("7. AI Investments", r"(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)|capacity (expansion|addition|investment)|new (facility|facilities|plant|factory|campus|fab)|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield|bolt-on|tuck-in|joint venture|purchase (commitments?|obligations?).{0,80}(\$|billion|million)|(acquisitions?|acquired|acquire).{0,100}(\bAI\b|data cent|rack|networking|\bcompute\b|servers?)|(\bAI\b|data cent|rack|networking|\bcompute\b|servers?).{0,100}(acquisitions?|acquired|acquire)", 400),
("8. Funding for AI Investments", r"equity offerings?|public offerings?|capital raise|bought deal|follow-on|at-the-market|underwritten|proceeds from (the )?(issuance|offering)|net proceeds|common shares offered|underwriting agreement|senior notes|convertible (notes|debt)|(notes|bonds) offering|(amend|upsiz|increas|extend|refinanc|new).{0,100}(credit (facility|agreement)|revolver|term (a |b )?loan)|(credit (facility|agreement)|revolver|term (a |b )?loan).{0,100}(amend|upsiz|increas|extend|refinanc)|available liquidity|liquidity of|vendor financing|customer financing|customer (cash )?deposits|advance payments?|(customers?|suppliers?).{0,80}(equity investment|invest(s|ed|ing) in)|special purpose (vehicle|entity)|off-balance", 400),
````

**After:**

````text
("6. Shortage, Pricing, and Backlog", r"(shortages?|lead times?|supply constraints?).{0,100}(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent)|(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent).{0,100}(shortages?|lead times?|supply constraints?)|sold out|on allocation|extended lead times?|supply[- ]constrained|capacity constrained|non-cancel(l)?able (customer )?(orders?|backlog|commitments?)|price (increases?|decreases?)|pricing (power|actions?)|backlog|remaining performance obligations?|\bRPO\b|book-to-bill|design wins?|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?", 400),
("7. AI Investments", r"(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)|capacity (expansion|addition|investment)|new (facility|facilities|plant|factory|campus|fab)|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield|bolt-on|tuck-in|joint ventures?.{0,100}(\bAI\b|artificial intelligence|data cent(er|re)s?|hyperscal)|(\bAI\b|artificial intelligence|data cent(er|re)s?|hyperscal).{0,100}joint ventures?|purchase (commitments?|obligations?).{0,80}(\$|billion|million)|(acquisitions?|acquired|acquire).{0,100}(\bAI\b|data cent|rack|networking|\bcompute\b|servers?)|(\bAI\b|data cent|rack|networking|\bcompute\b|servers?).{0,100}(acquisitions?|acquired|acquire)", 400),
("8. Funding for AI Investments", r"equity offerings?|public offerings?|capital raise|bought deal|follow-on|at-the-market|underwritten|proceeds from (the )?(issuance|offering)|net proceeds|common shares offered|underwriting agreement|senior notes|convertible (notes|debt)|(notes|bonds) offering|(amend|upsiz|increas|extend|refinanc|new).{0,100}(credit (facility|agreement)|revolver|term (a |b )?loan)|(credit (facility|agreement)|revolver|term (a |b )?loan).{0,100}(amend|upsiz|increas|extend|refinanc)|available liquidity|liquidity of|vendor financing|customer financing|customer (cash )?deposits|customer advances?|advances? from customers|advance payments?|(customers?|suppliers?).{0,80}(equity investment|invest(s|ed|ing) in)|special purpose (vehicle|entity)|off-balance", 400),
````

## AI Watchlist/AI Watchlist README.md

### Change 1: Files

**Before:**

*(nothing: new text added)*

**After:**

````text
- `AI Watchlist Shared Instructions.md`: the rules for every read in `Refresh Prompts.md`, including the reader script for reading files. It does not apply to `Prioritization Prompt.md`, which is self-contained and has its own rules and reader script.
````

### Change 2: Files

**Before:**

````text
- `archive/`: earlier versions of `Full Profiles.md` and `Watchlist.md`, and earlier prompts, kept for reference
````

**After:**

*(deleted)*

### Change 3: Full profiles > Financial status

**Before:**

````text
Can the company sustain its growth from the cash its business generates, in good times and in a downturn?
````

**After:**

````text
Can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?
````

### Change 4: Full profiles > Financial status

**Before:**

*(nothing: new text added)*

**After:**

````text
  - CapEx / D&A (figures)
````

### Change 5: Full profiles > Financial status

**Before:**

*(nothing: new text added)*

**After:**

````text
  - Cash runway (figures)
````

### Change 6: Watchlist > Summary table

**Before:**

*(nothing: new text added)*

**After:**

````text
  - Filing passages (filings)
````

### Change 7: Watchlist > Summary table

**Before:**

````text
How the company entered the watchlist, before tiering. A record, not a judgment of quality.
````

**After:**

````text
How the company entered the watchlist in the first run. A record, not a judgment of quality.
````

### Change 8: Data sources > Figures

**Before:**

````text
  - Gross margin vs 5-year low, the last four quarters' gross margin minus the lowest yearly gross margin of the last five years
````

**After:**

````text
  - Gross margin vs 5-year low, the last four quarters' gross margin minus the lowest yearly gross margin of the last five years (the number of years is shown when fewer than five)
````

### Change 9: Data sources > Figures

**Before:**

*(nothing: new text added)*

**After:**

````text
  - CapEx / D&A, capital expenditure over depreciation and amortization
````

### Change 10: Data sources > Figures

**Before:**

````text
  - Net debt or net cash, total debt minus cash and short-term investments, in the company's reporting currency
````

**After:**

````text
  - Net debt or net cash, total debt minus cash and short-term investments, in the company's reporting currency, with cash and short-term investments each shown
  - Cash runway, cash and short-term investments over trailing free cash outflow, in years, when free cash flow is negative
````

### Change 11: Data sources > Figures

**Before:**

````text
  - EV/sales, market cap plus total debt minus cash, divided by trailing sales
````

**After:**

````text
  - EV/sales, market cap plus total debt minus cash and short-term investments, divided by trailing sales
````

### Change 12: Data sources > Filings

**Before:**

*(nothing: new text added)*

**After:**

````text
  - Business and segments
````

### Change 13: Data sources > Filings

**Before:**

*(nothing: new text added)*

**After:**

````text
  - Customer deposits and advance payments
````

### Change 14: Data sources > Filings

**Before:**

*(nothing: new text added)*

**After:**

````text
- Broad terms that name a company's own core business, such as "nuclear" or "DRAM", count only where AI or data centers are mentioned within two sentences, so a company's own business doesn't flood its passages
````

### Change 15: Data sources > Context files

**Before:**

````text
These are reference documents the reads drew on for context, not data.
````

**After:**

````text
These are reference documents the reads draw on for context, not data.
````

### Change 16: Refresh process > Updating the tracking columns

**Before:**

````text
- Run `python3 "AI Watchlist/scripts/update_watchlist_tracking.py"` from the repository root, with `FMP_API_KEY` set
````

**After:**

````text
- Run `update_watchlist_tracking.py` from the repository root, with `FMP_API_KEY` set
````

### Change 17: Refresh process > Start

**Before:**

````text
- Run `python3 "AI Watchlist/scripts/watchlist_refresh.py" start --full SYMBOL [SYMBOL ...] --valuation SYMBOL [SYMBOL ...]`
````

**After:**

````text
- Run `watchlist_refresh.py start --full SYMBOL [SYMBOL ...] --valuation SYMBOL [SYMBOL ...]`
````

### Change 18: Refresh process > Start

**Before:**

````text
  - `watchlist_numbers.py`, for every company
  - `watchlist_news.py`, for every company
  - `watchlist_filings.py`, for full-refresh companies
````

**After:**

````text
  - `watchlist_numbers.py`, for every company: `SYMBOL_numbers.md` (the figures, each with its definition), `SYMBOL_figures.json` (the same figures as data, for building the read tables) and `SYMBOL_statements.json` (the full statements)
  - `watchlist_news.py`, for every company: `SYMBOL_news.md`
  - `watchlist_filings.py`, for full-refresh companies: `SYMBOL_filings.md`
````

### Change 19: Refresh process > One step per read

**Before:**

````text
1. Run `python3 "AI Watchlist/scripts/watchlist_refresh.py" build "READ"`, with the read's name, for example `build "Potential growth"`. It writes `scratch/READ.md`: one row per company that needs the read, holding only the inputs its prompt names, and an empty output column. For valuation-refresh companies, Potential growth and Financial status are taken from `Full Profiles.md`.
2. Run that read's prompt in `Refresh Prompts.md` for every row, writing each row's output into the table as you finish it.
````

**After:**

````text
1. Run `watchlist_refresh.py build "READ"`, with the read's name, for example `build "Potential growth"`. It writes `scratch/READ.md`: one row per company that needs the read, holding only the inputs its prompt names, and an empty output column. For valuation-refresh companies, Potential growth and Financial status are taken from `Full Profiles.md`.
2. Read `AI Watchlist Shared Instructions.md` in full, then run that read's prompt in `Refresh Prompts.md` for every row, writing each row's output into the table as you finish it.
````

### Change 20: Refresh process > Intermediate reads

**Before:**

````text
  - Built from the four growth figures, the gross margin vs 5-year low and revenue by segment (figures)
````

**After:**

````text
  - Built from the four growth figures, the gross margin vs 5-year low, revenue by segment, and the full financial statements when a figure needs explaining (figures)
````

### Change 21: Refresh process > Merge

**Before:**

````text
- Run `python3 "AI Watchlist/scripts/watchlist_refresh.py" merge`
````

**After:**

````text
- Run `watchlist_refresh.py merge`
````

### Change 22: Prioritization

**Before:**

*(nothing: new text added)*

**After:**

````text
- The prompt is self-contained: `AI Watchlist Shared Instructions.md` does not apply to it.
````

### Change 23: Finding new companies

**Before:**

````text
- `prompts/AI Sub-Sector Shortlist Prompt (Shortlist 1).md` picked the companies in each sub-sector from the screener, producing the candidate files and the sub-sector shortlists. A rerun of discovery would start here.
- `prompts/AI Sub-Sector Scenario Shortlist Prompt (Shortlist 2).md` and `prompts/AI Composite Shortlist Prompt (Shortlist 3).md` produced the scenario and composite shortlists.
````

**After:**

````text
- `AI Sub-Sector Shortlist Prompt (Shortlist 1).md` picked the companies in each sub-sector from the screener, producing the candidate files and the sub-sector shortlists. A rerun of discovery would start here.
- `AI Sub-Sector Scenario Shortlist Prompt (Shortlist 2).md` and `AI Composite Shortlist Prompt (Shortlist 3).md` produced the scenario and composite shortlists.
````

### Change 24: Finding new companies

**Before:**

````text
## Archived fields (first run, November 2026)

These fields, context files and sources belong to the first run. They appear only in the files in `archive/`, are kept for reference, and are not part of the refresh.

### Downturn exposure (in `archive/Full Profiles 2026-11.md`)
If the pessimistic scenario comes to pass, how much of the company's demand and earnings is at risk, and what cushions it?
- Raw data
  - Gross margin vs 5-year low (screener)
- Earlier reads
  - Sub-sectors
  - AI Role
  - Current growth
- Context
  - The pessimistic scenario in `AI Scenarios.md`

### Tier (in `archive/Watchlist 2026-11.md`)
Which companies to prioritize.
- **Strong**
  - Meaningful growth still ahead that the price does not already fully believe in, with nothing seriously undercutting it
- **Borderline**
  - Close to strong, held back by one problem
- **Mixed**
  - A real case for growth, with at least one real problem
- **Thin**
  - Little growth ahead, or problems that outweigh the case
- There is no cap on the number of companies in any tier
- Earlier reads
  - Overall case
  - Potential growth, Valuation, Financial status and Downturn exposure, where they helped

### Tier reason (in `archive/Watchlist 2026-11.md`)
Why the company is in its tier, naming both sides.
- Earlier reads
  - The same as Tier

### Context file
- `AI Scenarios.md`
  - A base and a pessimistic scenario for the AI buildout, with how each sub-sector fares in them

### Sources used in the first run
#### Screener
Built by the screener script `large_actives_with_metrics.py`.
- `company-screener`
  - The universe of companies, with market cap and industry
- `profile`
  - The company description
- `income-statement`, quarterly, last 12 quarters
  - Trailing sales, gross profit and net income (last four quarters)
  - Sales growth over the trailing twelve months, the last four quarters against the four before
  - Sales growth in the latest quarter, against the same quarter a year earlier
  - Trailing growth acceleration, this year's trailing growth minus last year's
  - Quarterly growth acceleration, the latest quarter's year-on-year growth minus the same figure four quarters earlier
- `income-statement`, annual
  - Gross margin vs 5-year low, the last four quarters' gross margin minus the lowest yearly gross margin of the last five years
- `balance-sheet-statement`, quarterly
  - Total debt and cash, from the latest quarter
- Calculated from the above, in USD
  - EV/sales, market cap plus total debt minus cash, divided by trailing sales
  - P/E, market cap divided by trailing net income

#### Prices
Fetched at a set closing date.
- `quote`
  - Price, market cap and 52-week high
- `stock-price-change`
  - 1-year price change
- Calculated from the above
  - EV/sales and P/E recomputed at that price, using the screener's sales, net income, debt and cash
  - Distance from the 52-week high
````

**After:**

*(deleted)*

## scripts/docs/Stock Scripts Documentation.md

### Change 1: numbers.py

**Before:**

*(nothing: new text added)*

**After:**

````text
- `GET /quote-short?symbol={CUR}USD`  (exchange rate, for a company that does not report in USD: EV/Sales and GAAP P/E are in USD)
````

### Change 2: numbers.py

**Before:**

*(nothing: new text added)*

**After:**

````text
  TTM is the last four quarters, or the last two half-years for a company that reports half-yearly (the report says so). Statement amounts are in the reporting currency, shown by its code where it is not USD.
````

### Change 3: numbers.py

**Before:**

````text
  2. **Key Metrics** — Gross Margin, FCF/Sales, ROIC, Debt/Sales, each with the 5-year trough and
````

**After:**

````text
  2. **Key Metrics** — Gross Margin, FCF/Sales, ROIC, Debt/Sales, Cash Runway (cash and short-term investments over TTM free cash outflow, in years, when FCF is negative), each with the 5-year trough and
````

### Change 4: numbers.py

**Before:**

````text
     D&A, Acquisitions, Shares Out, Working Capital, Total Debt, Cash, Net Debt. **Computed
````

**After:**

````text
     D&A, Acquisitions, Shares Out, Working Capital, Total Debt, Cash, Short-Term Investments, Net Debt (total debt minus cash and short-term investments, which EV/Sales and ROIC also use). **Computed
````

## AI Watchlist/scripts/watchlist_filings.py

```diff
@@ -13,10 +13,19 @@
 
 Searches:
-  - the company's own sub-sectors (from the summary table in AI Watchlist/Watchlist.md), using the
-    AI Data Extraction prompt's patterns, with specific terms from the Sub-Sector
-    Shortlist prompt for racks and electrical, which the extraction patterns lack;
+  - the company's own sub-sectors (from the summary table in AI Watchlist/Watchlist.md), named as
+    in the AI Data Extraction prompt and using its terms, except terms that name a company's own
+    core product (fuel cells, PPAs, contract manufacturing/EMS/ODM, heat exchangers, chillers,
+    air handlers, semiconductor equipment, DSPs), which flood that company's filings, and the
+    data center buildout downside terms (moratoriums, local opposition); racks and electrical
+    keep the watchlist's own, narrower terms, with the extraction prompt's targeted additions.
+    Broad terms that name a company's own core business (GATED below) count only with AI or
+    data center context within two sentences;
+  - business and segments (the segment-specific terms of extraction search 1), so AI Role has the
+    full segment breakdown where FMP's segment data is incomplete;
   - customer concentration;
-  - shortage, pricing and backlog (extraction search 6);
-  - AI investments (extraction search 7).
+  - shortage, pricing and backlog (extraction search 6; "non-cancelable" only before orders,
+    backlog or commitments, so lease wording doesn't match);
+  - AI investments (extraction search 7; "joint venture" is gated like the broad terms);
+  - customer deposits and advance payments (the deep dive's terms from extraction search 8).
 Context around each match is half the extraction prompt's window, widened to whole sentences.
 
@@ -42,39 +51,55 @@
 # name: (pattern, extraction window in characters)
 S = {
-    "Accelerators and chips": (r"\bGPUs?\b|\bTPUs?\b|\bASICs?\b|\bXPUs?\b|custom silicon|merchant silicon|accelerators?|accelerated comput|AI servers?|rack-scale|\bracks?\b|\bsilicon\b|Blackwell|Rubin|Trainium|\bchips?\b|semiconductors?|mixed fleets?", 400),
-    "CPUs": (r"\bCPUs?\b|server CPUs?|agentic CPU|\bXeon\b|\bEPYC\b|Graviton|Arm-based|CPU-to-GPU", 250),
-    "Racks and servers": (r"\bAI servers?\b|rack[- ]scale|rack[- ]level|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|hyperscale (servers?|infrastructure)|rack integration|(server|network|data ?cent(er|re)|rack)s? enclosures?", 250),
-    "Memory": (r"\bHBM\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\bCXL\b|KV cache|memory bandwidth|flash storage|memory.{0,60}(allocation|constrain|shortage|tight|lead times?|pricing|supply|capacity)|(allocation|constrain|shortage|tight|lead times?).{0,60}memory", 250),
-    "Wafers, foundry and packaging": (r"wafers?|foundr(y|ies)|TSMC|CoWoS|advanced packaging|2\.5D|3D packaging|sole[- ]source|single[- ]source|Amkor|leading[- ]edge", 250),
-    "Networking": (r"optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|NVLink|UALink|\bAEC\b|\bcopper\b|pluggables?|scale[- ]up|scale[- ]out|scale[- ]across|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking", 400),
+    "Business and Segments": (r"revenue by (segment|end market)|disaggregation of revenue|(segment|end market)s? (consists?|comprised|include)|\b(segments?|end markets?|product lines?)\b[^.%]{0,60}(represented|accounted for)[^.%]{0,40}\d", 400),
+    "Processors (Accelerators)": (r"\bGPUs?\b|\bTPUs?\b|\bASICs?\b|\bXPUs?\b|custom silicon|merchant silicon|accelerators?|accelerated comput|AI servers?|rack-scale|\bracks?\b|\bsilicon\b|Blackwell|Rubin|Trainium|\bchips?\b|semiconductors?|mixed fleets?|CUDA|ROCm", 400),
+    "Processors (CPUs)": (r"\bCPUs?\b|server CPUs?|agentic CPU|\bXeon\b|\bEPYC\b|Graviton|Arm-based|CPU-to-GPU", 250),
+    "Racks and Servers": (r"\bAI servers?\b|rack[- ]scale|rack[- ]level|\brack (servers?|systems?|integration|solutions?)\b|integrated rack|full[- ]rack|hyperscale (servers?|infrastructure)|rack integration|(server|network|data ?cent(er|re)|rack)s? enclosures?", 250),
+    "Memory": (r"\bHBM\d*E?\b|high[- ]bandwidth memory|\bDRAM\b|\bNAND\b|\bCXL\b|KV cache|memory bandwidth|flash storage|memory.{0,60}(allocation|constrain|shortage|tight|lead times?|pricing|supply|capacity)|(allocation|constrain|shortage|tight|lead times?).{0,60}memory|\b(LP)?DDR\d\b|\bSSDs?\b|context memory", 250),
+    "Wafers and Advanced Packaging": (r"wafers?|foundr(y|ies)|TSMC|CoWoS|advanced packaging|2\.5D|3D packaging|sole[- ]source|single[- ]source|Amkor|leading[- ]edge|lithography|\bEUV\b|wafer fab equipment|\bWFE\b", 250),
+    "Networking": (r"optical|transceivers?|co-packaged|\bCPO\b|silicon photonics|\blasers?\b|InfiniBand|Ethernet|NVLink|UALink|\bAEC\b|\bcopper\b|pluggables?|scale[- ]up|scale[- ]out|scale[- ]across|\b(400|800)G\b|1\.6T|1\.6 terabit|data center interconnect|AI networking|switch(es|ing)? (chips?|silicon)|\bNICs?\b|\bDPUs?\b", 400),
     "Cooling": (r"liquid[- ]cool(ing|ed)|air[- ]cool(ing|ed)|coolants?|cold plates?|\bCDUs?\b|direct-to-chip|immersion cooling|heat rejection|thermal management|rack density|power density", 250),
     "Power": (r"natural gas|gas turbines?|behind-the-meter|on-site (power|generation)|grid (connection|interconnection)|power (constraint|availability|infrastructure|shortage)|megawatts?|gigawatts?|\bGW\b|nuclear|geothermal|energy storage|transformers?|switchgear", 250),
-    "Electrical equipment": (r"power transformers?|distribution transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|uninterruptible power|backup power|power conversion|solid[- ]state transformers?|\b800 ?V\b|data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?", 250),
-    "Data center buildout": (r"data cent(er|re) (construction|capacity|delays?|buildout|build-out|development)|powered shell|colocation|time to power|permits?.{0,80}data cent|data cent.{0,80}permits?|capacity coming online|bought but not deployed|deployment delays", 250),
-    "Models and inference": (r"\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|quantization|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)", 150),
-    "Agents, runtime and orchestration": (r"agentic|\bagents?\b.{0,80}(\bAI\b|model|LLM|software|autonomous)|(\bAI\b|model|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|agent harness|harness.{0,40}(agent|model)|stateful|sandbox|agent memory|vector database|knowledge graph", 150),
-    "Trust and security": (r"non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?|model)|(\bAI\b|agents?|model).{0,100}(governance|observability)", 250),
-    "Protocols and tools": (r"\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|agent gateways?", 250),
-    "Data and proprietary IP": (r"proprietary (data|datasets?|models?|algorithms?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|(intellectual property|\bIP\b|proprietary).{0,60}(\bAI\b|machine learning|training data|\bLLMs?\b)|(\bAI\b|machine learning|training data|\bLLMs?\b).{0,60}(intellectual property|\bIP\b|proprietary)", 150),
-    "Customer concentration": (r"customers?.{0,80}(accounted for|represented).{0,60}(%|percent)|top (10|ten) customers|customer concentration|largest customers?", 250),
-    "Shortage, pricing and backlog": (r"(shortages?|lead times?|supply constraints?).{0,100}(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent)|(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent).{0,100}(shortages?|lead times?|supply constraints?)|sold out|on allocation|extended lead times?|supply[- ]constrained|capacity constrained|non-cancel(l)?able|price (increases?|decreases?)|pricing (power|actions?)|backlog|remaining performance obligations?|\bRPO\b|book-to-bill|design wins?|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?", 400),
-    "AI investments": (r"(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)|capacity (expansion|addition|investment)|new (facility|facilities|plant|factory|campus|fab)|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield|bolt-on|tuck-in|joint venture|purchase (commitments?|obligations?).{0,80}(\$|billion|million)|(acquisitions?|acquired|acquire).{0,100}(\bAI\b|data cent|rack|networking|\bcompute\b|servers?)|(\bAI\b|data cent|rack|networking|\bcompute\b|servers?).{0,100}(acquisitions?|acquired|acquire)", 400),
+    "Electrical Equipment": (r"power transformers?|distribution transformers?|\bswitchgear\b|switchboards?|circuit breakers?|modular substations?|\bHVDC\b|power distribution|\bbusways?\b|\bbusbars?\b|\bPDUs?\b|uninterruptible power|backup power|power conversion|solid[- ]state transformers?|\b800 ?V\b|data ?cent(er|re)s?[^.]{0,60}(electrical|power distribution|power systems?)|(electrical|power distribution|power systems?)[^.]{0,60}data ?cent(er|re)s?|rectifiers?|DC-DC|electrical (equipment|infrastructure|contractors?)|prefabricated (electrical|power)|(backup|standby) generators?", 250),
+    "Data Center Buildout": (r"data cent(er|re) (construction|capacity|delays?|buildout|build-out|development)|powered shell|colocation|time to power|permits?.{0,80}data cent|data cent.{0,80}permits?|capacity coming online|bought but not deployed|deployment delays", 250),
+    "Models and Inference": (r"\binference\b|\bLLMs?\b|large language models?|foundation models?|AI-native|quantization|\btokens?\b.{0,60}(cost|price|pricing|usage)|usage-based pricing|consumption-based pricing|fine-tun(ed|ing)", 150),
+    "Runtime": (r"agentic|\bagents?\b.{0,80}(\bAI\b|model|LLM|software|autonomous)|(\bAI\b|model|LLM|autonomous).{0,80}\bagents?\b|runtime|orchestration|agent harness|harness.{0,40}(agent|model)|stateful|sandbox|agent memory", 150),
+    "Trust": (r"non-human identity|machine identity|privileged access|prompt injection|guardrails|(governance|observability).{0,100}(\bAI\b|agents?|model)|(\bAI\b|agents?|model).{0,100}(governance|observability)|secrets management", 250),
+    "Tools": (r"\bMCP\b|model context protocol|\bA2A\b|agent-to-agent|x402|NLWeb|agent gateways?|agentic commerce|API management|integration platform", 250),
+    "Data": (r"proprietary (data|datasets?|models?|algorithms?)|training data|domain-specific|system of record|AI-(powered|enabled)|embedded AI|data readiness|(intellectual property|\bIP\b|proprietary).{0,60}(\bAI\b|machine learning|training data|\bLLMs?\b)|(\bAI\b|machine learning|training data|\bLLMs?\b).{0,60}(intellectual property|\bIP\b|proprietary)|vector databases?|knowledge graphs?|data licensing|licens(e|ing) (of )?(our |its )?data|retrieval[- ]augmented|\bRAG\b", 150),
+    "Customer Concentration": (r"customers?.{0,80}(accounted for|represented).{0,60}(%|percent)|top (10|ten) customers|customer concentration|largest customers?", 250),
+    "Shortage, Pricing, and Backlog": (r"(shortages?|lead times?|supply constraints?).{0,100}(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent)|(memory|HBM|DRAM|NAND|wafers?|packaging|components?|power|transformers?|optical|lasers?|GPUs?|chips?|\bAI\b|data cent).{0,100}(shortages?|lead times?|supply constraints?)|sold out|on allocation|extended lead times?|supply[- ]constrained|capacity constrained|non-cancel(l)?able (customer )?(orders?|backlog|commitments?)|price (increases?|decreases?)|pricing (power|actions?)|backlog|remaining performance obligations?|\bRPO\b|book-to-bill|design wins?|multi-?year (agreements?|contracts?|visibility|programs?)|customer commitments?", 400),
+    "Customer Deposits": (r"customer (cash )?deposits|customer advances?|advances? from customers|advance payments?", 250),
+    "AI Investments": (r"(capital expenditures?|\bcapex\b).{0,100}(\$|%|billion|million)|(\$|billion|million).{0,60}(capital expenditures?|\bcapex\b)|capacity (expansion|addition|investment)|new (facility|facilities|plant|factory|campus|fab)|production ramp|ramp(ing)? (up )?(production|capacity)|greenfield|brownfield|bolt-on|tuck-in|joint venture|purchase (commitments?|obligations?).{0,80}(\$|billion|million)|(acquisitions?|acquired|acquire).{0,100}(\bAI\b|data cent|rack|networking|\bcompute\b|servers?)|(\bAI\b|data cent|rack|networking|\bcompute\b|servers?).{0,100}(acquisitions?|acquired|acquire)", 400),
 }
 
 SUBSECTOR_SEARCHES = {
-    "processors": ["Accelerators and chips", "CPUs"],
-    "racks": ["Racks and servers"],
+    "processors": ["Processors (Accelerators)", "Processors (CPUs)"],
+    "racks": ["Racks and Servers"],
     "memory": ["Memory"],
-    "wafers": ["Wafers, foundry and packaging"],
+    "wafers": ["Wafers and Advanced Packaging"],
     "networking": ["Networking"],
     "cooling": ["Cooling"],
     "power": ["Power"],
-    "electrical": ["Electrical equipment", "Data center buildout"],
-    "runtime": ["Models and inference", "Agents, runtime and orchestration"],
-    "trust": ["Trust and security"],
-    "tools": ["Protocols and tools"],
-    "data": ["Data and proprietary IP"],
+    "electrical": ["Electrical Equipment", "Data Center Buildout"],
+    "runtime": ["Models and Inference", "Runtime"],
+    "trust": ["Trust"],
+    "tools": ["Tools"],
+    "data": ["Data"],
 }
-ALWAYS = ["Customer concentration", "Shortage, pricing and backlog", "AI investments"]
+ALWAYS = ["Business and Segments", "Customer Concentration", "Shortage, Pricing, and Backlog", "AI Investments", "Customer Deposits"]
+
+# Broad terms that name a company's own core business (a nuclear operator's "nuclear", a memory maker's "DRAM")
+# match in nearly every paragraph of its filings. A match on one of these counts only when AI or data center
+# context appears within two sentences of it.
+GATED = {
+    "Power": r"nuclear|natural gas|geothermal",
+    "Memory": r"\bDRAM\b|\bNAND\b|\bSSDs?\b",
+    "Processors (Accelerators)": r"\bGPUs?\b|accelerated comput|semiconductors?|\bchips?\b",
+    "Networking": r"optical|Ethernet",
+    "Cooling": r"thermal management",
+    "AI Investments": r"joint venture",
+}
+CONTEXT = (r"\bAI\b|artificial intelligence|data ?cent(er|re)s?|hyperscal|cloud (service )?providers?|"
+           r"generative|\binference\b|large language|\bLLMs?\b|machine learning")
 
 
@@ -93,5 +118,22 @@
         pat, w = S[name]
         w = int(w * WINDOW)
+        gate = GATED.get(name)
         for m in re.finditer(pat, t, re.I):
+            if gate and re.fullmatch(gate, m.group(0), re.I):
+                a = m.start()
+                for _ in range(3):
+                    a = t.rfind(". ", 0, a)
+                    if a < 0:
+                        break
+                a = max(a, 0)
+                b = m.end()
+                for _ in range(3):
+                    nb = t.find(". ", b + 1)
+                    if nb < 0:
+                        b = len(t)
+                        break
+                    b = nb
+                if not re.search(CONTEXT, t[a:b], re.I):
+                    continue
             s, e = max(0, m.start() - w), min(len(t), m.end() + w)
             # Widen to whole sentences, unless the sentence boundary is more than SNAP characters away.
```

## AI Watchlist/scripts/watchlist_numbers.py

```diff
@@ -105,5 +105,6 @@
           if sf(x.get("grossProfit")) is not None and sf(x.get("revenue"))]
     f["gm"] = gm
-    f["gm_vs_low"] = (gm - min(ms)) if gm is not None and len(ms) >= 5 else None
+    f["gm_vs_low"] = (gm - min(ms)) if gm is not None and ms else None
+    f["gm_years"] = len(ms)
 
     # Financial status (Strength pass definitions)
@@ -117,13 +118,18 @@
         sbc = s([c for _, c in rows], "stockBasedCompensation")
         capex = s([c for _, c in rows], "capitalExpenditure")
-        f.update(ocf=ocf, ocf_m=div(ocf, r), fcf_m=div(fcf, r), capex_m=div(abs(capex), r),
-                 sbc_m=div(sbc, r) if sbc else None)
+        da = s([c for _, c in rows], "depreciationAndAmortization")
+        f.update(ocf=ocf, fcf=fcf, ocf_m=div(ocf, r), fcf_m=div(fcf, r), capex_m=div(abs(capex), r),
+                 sbc_m=div(sbc, r) if sbc else None, capex_da=div(abs(capex), da) if da else None)
     if bal:
         b = bal[0]
         debt = sf(b.get("totalDebt"))
         cash = sf(b.get("cashAndShortTermInvestments")) or sf(b.get("cashAndCashEquivalents"))
+        f.update(cash_only=sf(b.get("cashAndCashEquivalents")), sti=sf(b.get("shortTermInvestments")))
         f.update(debt=debt, cash=cash,
                  net_debt=(debt - cash) if debt is not None and cash is not None else None,
                  debt_ocf=div(debt, f.get("ocf")) if f.get("ocf") and f["ocf"] > 0 else None)
+        # Cash runway: years of cash and short-term investments at the current rate of free cash outflow.
+        if f.get("fcf") is not None and f["fcf"] < 0 and cash is not None:
+            f["runway"] = cash / -f["fcf"]
     if len(inc) > n:
         cur = sf(inc[0].get("weightedAverageShsOut")) or sf(inc[0].get("weightedAverageShsOutDil"))
@@ -169,4 +175,9 @@
 
 
+def yrs(n):
+    """Shown after a five-year figure that covers fewer than five years, e.g. " (4 yrs)"."""
+    return f" ({n} yr{'s' if n != 1 else ''})" if n and n < 5 else ""
+
+
 def bn(v):
     return "-" if v is None else f"${v / 1e9:,.2f}B"
@@ -183,5 +194,8 @@
     nd = f.get("net_debt")
     netdebt = "-" if nd is None else (f"net cash {abs(nd) / 1e9:,.1f}B" if nd < 0 else f"net debt {nd / 1e9:,.1f}B")
-    if f.get("currency"):
+    if nd is not None and f.get("cash_only") is not None:
+        split = f"cash {f['cash_only'] / 1e9:,.1f}B, short-term investments {(f.get('sti') or 0) / 1e9:,.1f}B"
+        netdebt += f" ({f['currency']}; {split})" if f.get("currency") else f" ({split})"
+    elif f.get("currency"):
         netdebt += f" ({f['currency']})"
     if f.get("debt_ocf") is not None:
@@ -191,4 +205,10 @@
     else:
         dto = "-"
+    if f.get("runway") is not None:
+        runway = f"{f['runway']:.1f} yrs"
+    elif f.get("fcf") is not None and f["fcf"] >= 0:
+        runway = "n/a (FCF positive)"
+    else:
+        runway = "-"
     hist = " / ".join(f"{lbl} {pct(v)}" for lbl, v in f["fcf_hist"]) or "-"
     sc = "-" if f.get("shares") is None else f"{f['shares'] * 100:+.1f}%"
@@ -209,5 +229,5 @@
          f"| 4Q growth accel | {pp(f.get('acc_q'))} | Latest-period YoY growth minus the same figure a year earlier |",
          f"| Gross margin (TTM) | {pct(f.get('gm'))} | Gross profit / sales, TTM |",
-         f"| Gross margin vs 5-yr low | {pp(f.get('gm_vs_low'))} | TTM gross margin minus the lowest of the last five fiscal years (blank with fewer than five) |",
+         f"| Gross margin vs 5-yr low | {pp(f.get('gm_vs_low'))}{yrs(f.get('gm_years')) if f.get('gm_vs_low') is not None else ''} | TTM gross margin minus the lowest of the last five fiscal years (the number of years is shown when fewer than five) |",
          "", "## Financial status", "",
          "| Figure | Value | Definition |", "|---|---|---|",
@@ -215,13 +235,15 @@
          f"| FCF margin (TTM) | {pct(f.get('fcf_m'))} | Free cash flow (OCF minus capital spending) / sales |",
          f"| Capex (% of sales, TTM) | {pct(f.get('capex_m'))} | Capital spending / sales |",
+         f"| CapEx / D&A | {pct(f.get('capex_da'))} | Capital spending / depreciation and amortization, TTM (150% means 1.5x) |",
          f"| SBC (% of sales, TTM) | {pct(f.get('sbc_m'))} | Stock-based compensation / sales (dash where not broken out) |",
          f"| FCF margin (last 5 FY) | {hist} | Free cash flow / sales, each fiscal year |",
          f"| Share count change (YoY) | {sc} | Basic weighted shares, latest period vs a year earlier |",
          f"| Debt / OCF | {dto} | Total debt (including leases) / TTM operating cash flow |",
-         f"| Net debt or net cash | {netdebt} | Total debt minus cash and short-term investments, latest balance sheet |",
+         f"| Cash runway | {runway} | Cash and short-term investments / TTM free cash outflow, in years (n/a when FCF is positive) |",
+         f"| Net debt or net cash | {netdebt} | Total debt minus cash and short-term investments, latest balance sheet; each shown in brackets |",
          "", "## Valuation", "",
          "| Figure | Value | Definition |", "|---|---|---|",
          f"| Price | {price} | Latest quote |",
-         f"| EV/sales | {evs} | (Market cap + total debt - cash) / sales TTM, in USD |",
+         f"| EV/sales | {evs} | (Market cap + total debt - cash and short-term investments) / sales TTM, in USD |",
          f"| P/E | {pe} | Market cap / net income TTM, in USD (blank when net income is zero or negative) |",
          f"| 1-yr price change | {chg} | From stock-price-change |",
```

## AI Watchlist/scripts/watchlist_refresh.py

```diff
@@ -55,6 +55,6 @@
     "Potential growth": (["Sub-sectors", "AI Role", "Current growth", "Sales TTM", "Market cap", "Filings file"],
                          ["Potential growth"]),
-    "Financial status": (["OCF margin (TTM)", "FCF margin (TTM)", "Capex (% of sales, TTM)", "SBC (% of sales, TTM)",
-                          "FCF margin (last 5 FY)", "Share count change (YoY)", "Debt / OCF", "Net debt or net cash",
+    "Financial status": (["OCF margin (TTM)", "FCF margin (TTM)", "Capex (% of sales, TTM)", "CapEx / D&A", "SBC (% of sales, TTM)",
+                          "FCF margin (last 5 FY)", "Share count change (YoY)", "Debt / OCF", "Net debt or net cash", "Cash runway",
                           "Gross margin vs 5-yr low", "Filings file", "Statements file"], ["Financial status"]),
     "Valuation": (["EV/sales", "P/E", "1-yr price change", "vs 52-week high", "Gross margin vs 5-yr low",
```

## scripts/stock scripts/numbers.py

```diff
@@ -103,7 +103,26 @@
     return None if any(x is None for x in part) else sum(part)
 
+def periods_per_year(inc_q):
+    """4 for quarterly reporters, 2 for half-yearly ones (latest two periods more than 120 days apart).
+    TTM is then the last 4 quarters or the last 2 half-years."""
+    ds = sorted([x["date"] for x in (inc_q or []) if x.get("date")], reverse=True)[:2]
+    if len(ds) == 2 and (datetime.fromisoformat(ds[0]) - datetime.fromisoformat(ds[1])).days > 120:
+        return 2
+    return 4
+
 # ============================================================================
 # Fetch
 # ============================================================================
+
+def fx_rate(cur):
+    """USD per unit of the reporting currency, from FMP quote-short (same method as the watchlist)."""
+    if not cur or cur == "USD":
+        return 1.0
+    for sym, inv in ((f"{cur}USD", False), (f"USD{cur}", True)):
+        time.sleep(API_DELAY)
+        d = _get(f"{FMP_BASE}/quote-short?symbol={sym}&apikey={FMP_API_KEY}", "fx", cur)
+        if isinstance(d, list) and d and d[0].get("price"):
+            return 1.0 / d[0]["price"] if inv else d[0]["price"]
+    return None
 
 def _get(url, label, ticker):
@@ -185,4 +204,7 @@
     equity = g(bal, "totalEquity")
     cash = g(bal, "cashAndCashEquivalents")
+    sti = g(bal, "shortTermInvestments")
+    # Net debt, EV and ROIC count cash and short-term investments together (as the watchlist does).
+    cash_sti = g(bal, "cashAndShortTermInvestments") or ((cash or 0) + (sti or 0) if cash is not None else None)
     goodwill = g(bal, "goodwill")
 
@@ -203,8 +225,8 @@
     if ni is not None and tax_rate is not None and equity is not None and debt is not None:
         nopat = ni + (abs(int_exp) if int_exp else 0) * (1 - tax_rate)
-        inv_cap = equity + debt - (cash or 0)
+        inv_cap = equity + debt - (cash_sti or 0)
         roic = div(nopat, inv_cap)
 
-    net_debt = (debt - cash) if debt is not None and cash is not None else None
+    net_debt = (debt - cash_sti) if debt is not None and cash_sti is not None else None
     abs_capex = abs(capex) if capex is not None else None
 
@@ -236,8 +258,10 @@
         "total_debt": debt,
         "cash": cash,
+        "sti": sti,
+        "cash_sti": cash_sti,
         "net_debt": net_debt,
         "debt_to_sales": div(debt, rev),
         "debt_to_assets": div(debt, assets),
-        "debt_to_ocf": div(debt, ocf),
+        "debt_to_ocf": div(debt, ocf) if ocf is not None and ocf > 0 else None,
         "interest_coverage": div(ebit, abs(int_exp)) if int_exp else None,
         "goodwill_to_sales": div(goodwill, rev),
@@ -275,9 +299,10 @@
 
 def ttm_metrics(inc_q, bal_q, cf_q, use_sm):
-    """TTM: sum last 4 quarters of flows, latest quarter of balance-sheet stocks."""
-    inc = sorted([x for x in (inc_q or []) if x.get("date")], key=lambda x: x["date"], reverse=True)[:4]
-    cf = sorted([x for x in (cf_q or []) if x.get("date")], key=lambda x: x["date"], reverse=True)[:4]
+    """TTM: sum the last 4 quarters (or last 2 half-years) of flows, latest period of balance-sheet stocks."""
+    n = periods_per_year(inc_q)
+    inc = sorted([x for x in (inc_q or []) if x.get("date")], key=lambda x: x["date"], reverse=True)[:n]
+    cf = sorted([x for x in (cf_q or []) if x.get("date")], key=lambda x: x["date"], reverse=True)[:n]
     bal = sorted([x for x in (bal_q or []) if x.get("date")], key=lambda x: x["date"], reverse=True)
-    if len(inc) < 4 or len(cf) < 4:
+    if len(inc) < n or len(cf) < n:
         return None
     s = lambda lst, k: (lambda vals: None if any(v is None for v in vals) else sum(vals))(
@@ -293,4 +318,6 @@
     acq = s(cf, "acquisitionsNet"); shares = sf(inc[0].get("weightedAverageShsOut"))
     debt = b("totalDebt"); cash = b("cashAndCashEquivalents"); equity = b("totalEquity")
+    sti = b("shortTermInvestments")
+    cash_sti = b("cashAndShortTermInvestments") or ((cash or 0) + (sti or 0) if cash is not None else None)
     assets = b("totalAssets"); ca = b("totalCurrentAssets"); cl = b("totalCurrentLiabilities")
     goodwill = b("goodwill")
@@ -301,5 +328,5 @@
     if ni is not None and tax_rate is not None and equity is not None and debt is not None:
         nopat = ni + (abs(int_exp) if int_exp else 0) * (1 - tax_rate)
-        roic = div(nopat, equity + debt - (cash or 0))
+        roic = div(nopat, equity + debt - (cash_sti or 0))
 
     return {
@@ -314,8 +341,10 @@
         "capex_to_sales": div(abs(capex) if capex is not None else None, rev),
         "da_to_sales": div(da, rev),
-        "total_debt": debt, "cash": cash, "net_debt": (debt - cash) if debt is not None and cash is not None else None,
-        "debt_to_sales": div(debt, rev), "debt_to_assets": div(debt, assets), "debt_to_ocf": div(debt, ocf),
+        "total_debt": debt, "cash": cash, "sti": sti, "cash_sti": cash_sti,
+        "net_debt": (debt - cash_sti) if debt is not None and cash_sti is not None else None,
+        "debt_to_sales": div(debt, rev), "debt_to_assets": div(debt, assets),
+        "debt_to_ocf": div(debt, ocf) if ocf is not None and ocf > 0 else None,
         "interest_coverage": div(ebit, abs(int_exp)) if int_exp else None,
-        "goodwill_to_sales": div(goodwill, rev), "roic": roic, "_oi": oi,
+        "goodwill_to_sales": div(goodwill, rev), "roic": roic, "_oi": oi, "net_income": ni,
     }
 
@@ -329,36 +358,36 @@
     return [(x["date"], period_label(x), sf(x.get("revenue"))) for x in rows]
 
-def annual_accel(qr):
-    """TTM 4-quarter-sum basis. Returns up to 3 rows: (label, yoy_growth, accel_pp)."""
+def annual_accel(qr, n=4):
+    """TTM basis (last 4 quarters, or last 2 half-years when n=2). Returns up to 3 rows: (label, yoy_growth, accel_pp)."""
     rev = [r for _, _, r in qr]
     labels = [l for _, l, _ in qr]
     def ttm(a):
-        return ssum(rev, a, a + 4)
-    # growth at window-start s: TTM(s)/TTM(s+4) - 1 ; windows Y0,Y-1,Y-2,Y-3 at s=0,4,8,12
+        return ssum(rev, a, a + n)
+    # growth at window-start s: TTM(s)/TTM(s+n) - 1 ; windows Y0,Y-1,Y-2,Y-3 at s=0,n,2n,3n
     growth = {}
-    for s in (0, 4, 8, 12):
-        cur, prev = ttm(s), ttm(s + 4)
+    for s in (0, n, 2 * n, 3 * n):
+        cur, prev = ttm(s), ttm(s + n)
         growth[s] = (cur / prev - 1) if (cur and prev) else None
     rows = []
-    for s in (0, 4, 8):
-        if len(rev) < s + 8:
+    for s in (0, n, 2 * n):
+        if len(rev) < s + 2 * n:
             break
         g = growth[s]
-        a = (g - growth[s + 4]) if (g is not None and growth.get(s + 4) is not None) else None
+        a = (g - growth[s + n]) if (g is not None and growth.get(s + n) is not None) else None
         label = f"TTM to {labels[s]}" if s < len(labels) else "-"
         rows.append((label, g, a))
     return rows
 
-def quarterly_accel(qr):
-    """Single-quarter YoY. Returns up to 4 rows: (quarter_label, yoy_growth, accel_pp)."""
+def quarterly_accel(qr, n=4):
+    """Single-period YoY (quarters, or half-years when n=2). Returns up to 4 rows: (label, yoy_growth, accel_pp)."""
     rev = [r for _, _, r in qr]
     labels = [l for _, l, _ in qr]
     def yoy(i):
-        if i + 4 < len(rev) and rev[i] is not None and rev[i + 4] not in (None, 0):
-            return rev[i] / rev[i + 4] - 1
+        if i + n < len(rev) and rev[i] is not None and rev[i + n] not in (None, 0):
+            return rev[i] / rev[i + n] - 1
         return None
     rows = []
     for i in range(4):
-        if i + 4 >= len(rev):
+        if i + n >= len(rev):
             break
         g = yoy(i)
@@ -417,34 +446,36 @@
 # ============================================================================
 
-def gaap_pe(inc_q, price):
-    eps = [sf(x.get("eps")) for x in sorted([y for y in (inc_q or []) if y.get("date")],
-                                            key=lambda x: x["date"], reverse=True)[:4]]
-    eps = [e for e in eps if e is not None]
-    if len(eps) < 4 or price is None:
-        return None
-    tot = sum(eps)
-    return div(price, tot) if tot > 0 else None
-
-def adj_pe(earn, price):
+def gaap_pe(quote, ttm, fx):
+    """Market cap / TTM net income, both in USD (same as the watchlist). Using market cap rather
+    than price / EPS avoids mixing a USD ADR price with per-share earnings in another currency."""
+    mc = sf(quote[0].get("marketCap")) if isinstance(quote, list) and quote else None
+    ni = (ttm or {}).get("net_income")
+    if mc is None or fx is None or ni is None or ni <= 0:
+        return None
+    return mc / (ni * fx)
+
+def adj_pe(earn, price, n=4):
     if not earn or price is None:
         return None
     acts = [sf(x.get("epsActual")) for x in sorted([y for y in earn if y.get("date")],
                                                    key=lambda x: x["date"], reverse=True)]
-    acts = [a for a in acts if a is not None][:4]
-    if len(acts) < 4:
+    acts = [a for a in acts if a is not None][:n]
+    if len(acts) < n:
         return None
     tot = sum(acts)
     return div(price, tot) if tot > 0 else None
 
-def ev_to_sales(quote, ttm, bal_q):
-    if not quote or not ttm:
+def ev_to_sales(quote, ttm, fx):
+    """(Market cap + total debt - cash and short-term investments) / TTM sales, in USD (same as the watchlist): debt, cash
+    and sales are in the reporting currency, so they are converted before combining with market cap."""
+    if not quote or not ttm or fx is None:
         return None
     mc = sf(quote[0].get("marketCap")) if isinstance(quote, list) and quote else None
     rev = ttm.get("revenue")
     debt = ttm.get("total_debt")
-    cash = ttm.get("cash")
+    cash = ttm.get("cash_sti")
     if mc is None or rev in (None, 0) or debt is None or cash is None:
         return None
-    return (mc + debt - cash) / rev
+    return (mc + (debt - cash) * fx) / (rev * fx)
 
 def monthly_closes(price):
@@ -472,4 +503,8 @@
     qtr, qtr_dates, qtr_labels = qtr[-5:], qtr_dates[-5:], qtr_labels[-5:]    # last 5 quarters
     ttm = ttm_metrics(raw["inc_q"], raw["bal_q"], raw["cf_q"], use_sm)
+    n = periods_per_year(raw["inc_q"])
+    currency = (sorted([x for x in (raw["inc_q"] or []) if x.get("date")], key=lambda x: x["date"],
+                       reverse=True) or [{}])[0].get("reportedCurrency")
+    fx = fx_rate(currency)
 
     # operating leverage series (annual + quarterly)
@@ -487,5 +522,5 @@
     ttm_yoy = None
     _rev = [r for _, _, r in qr]
-    cur, prev = ssum(_rev, 0, 4), ssum(_rev, 4, 8)
+    cur, prev = ssum(_rev, 0, n), ssum(_rev, n, 2 * n)
     if cur and prev:
         ttm_yoy = cur / prev - 1
@@ -496,4 +531,6 @@
     gm_trough = min([v for v in gm_series if v is not None], default=None)
     fcfs_trough = min([v for v in fcfs_series if v is not None], default=None)
+    gm_years = len([v for v in gm_series if v is not None])
+    fcfs_years = len([v for v in fcfs_series if v is not None])
 
     quote = raw.get("quote")
@@ -511,12 +548,14 @@
         "qtr": qtr, "qtr_dates": qtr_dates, "qtr_labels": qtr_labels, "qtr_oplev": qtr_oplev,
         "ttm": ttm, "ttm_yoy": ttm_yoy,
-        "annual_accel": annual_accel(qr), "quarterly_accel": quarterly_accel(qr),
-        "gm_trough": gm_trough, "fcfs_trough": fcfs_trough,
+        "annual_accel": annual_accel(qr, n), "quarterly_accel": quarterly_accel(qr, n),
+        "gm_trough": gm_trough, "fcfs_trough": fcfs_trough, "gm_years": gm_years, "fcfs_years": fcfs_years,
+        "semi": n == 2,
         "segs": segs, "seg_fy": seg_fy, "seg_prior_fy": seg_prior_fy, "seg_cov": seg_cov,
         "price": price, "year_high": year_high, "monthly_closes": mcloses, "trough_price": trough_price,
-        "ev_sales": ev_to_sales(quote, ttm, raw.get("bal_q")),
-        "gaap_pe": gaap_pe(raw["inc_q"], price),
-        "adj_pe": adj_pe(raw.get("earn"), price),
+        "ev_sales": ev_to_sales(quote, ttm, fx),
+        "gaap_pe": gaap_pe(quote, ttm, fx),
+        "adj_pe": adj_pe(raw.get("earn"), price, n),
         "sm_label": (ttm or {}).get("sm_src", "S&M"),
+        "currency": currency,
     }
 
@@ -534,6 +573,10 @@
     return f"{v*100:+.1f}pp" if v is not None else "-"
 
-def f_b(v):
-    return f"${v/1e9:,.2f}B" if v is not None else "-"
+def f_b(v, cur=None):
+    """An amount in billions. Statement amounts are in the reporting currency: "$" for US dollars,
+    otherwise the currency code (e.g. 1.23B TWD)."""
+    if v is None:
+        return "-"
+    return f"${v/1e9:,.2f}B" if cur in (None, "USD") else f"{v/1e9:,.2f}B {cur}"
 
 def f_x(v):
@@ -558,4 +601,5 @@
     """Full annual (with deltas/TTM/avg/CAGR/CV) + quarterly tables."""
     sm = bundle["sm_label"]
+    cur = bundle.get("currency")
     # Core figures: the reported amounts and the two margins. Computed figures: ratios and
     # figures derived from the core ones. Each group is its own table.
@@ -576,5 +620,6 @@
         ("Total Debt ($B)", "total_debt", "${:,.2f}", 1e9),
         ("Cash ($B)", "cash", "${:,.2f}", 1e9),
-        ("Net Debt ($B)", "net_debt", "${:,.2f}", 1e9),
+        ("Short-Term Investments ($B)", "sti", "${:,.2f}", 1e9),
+        ("Net Debt: Debt − Cash − ST Inv. ($B)", "net_debt", "${:,.2f}", 1e9),
     ]
     computed_rows = [
@@ -597,4 +642,8 @@
         ("ROIC", "roic", "{:.1%}", 1),
     ]
+    # Statement amounts are in the reporting currency: show its code instead of "$" when it is not USD.
+    if cur and cur != "USD":
+        relabel = lambda rows: [(l.replace("($B)", f"(B {cur})"), k, f.replace("$", ""), d) for l, k, f, d in rows]
+        core_rows, computed_rows = relabel(core_rows), relabel(computed_rows)
 
     ann, ttm = bundle["ann"], bundle["ttm"]
@@ -673,9 +722,12 @@
     ttm = bundle["ttm"] or {}
     md = [f"# Numbers: {t}", f"*Generated: {datetime.now().strftime('%Y-%m-%d')}*", ""]
+    if bundle.get("semi"):
+        md += ["*This company reports half-yearly: TTM is the last two half-years, and the quarterly "
+               "acceleration and quarterly tables show half-years.*", ""]
 
     # --- 1. Sales ---
     md.append("## 1. Sales")
     md.append("")
-    md.append(f"**TTM Sales:** {f_b(ttm.get('revenue'))}  |  **TTM YoY Growth:** {f_pct(bundle['ttm_yoy'])}")
+    md.append(f"**TTM Sales:** {f_b(ttm.get('revenue'), bundle.get('currency'))}  |  **TTM YoY Growth:** {f_pct(bundle['ttm_yoy'])}")
     md.append("")
     md.append("**Annual acceleration.** *Growth = trailing 12 months (sum of the last 4 quarters) "
@@ -705,5 +757,5 @@
         md.append("|---|---|---|---|---|")
         for name, val, p, pv, yoy in bundle["segs"]:
-            md.append(f"| {name} | {f_b(val)} | {f_pct_abs(p)} | {f_b(pv)} | {f_pct(yoy)} |")
+            md.append(f"| {name} | {f_b(val, bundle.get('currency'))} | {f_pct_abs(p)} | {f_b(pv, bundle.get('currency'))} | {f_pct(yoy)} |")
         md.append("")
         cov = bundle.get("seg_cov")
@@ -718,14 +770,21 @@
     md.append("## 2. Key Metrics")
     md.append("")
-    md.append("*5yr Trough = the worst single fiscal year for the metric over the last 5 years. "
+    md.append("*5yr Trough = the worst single fiscal year for the metric over the last 5 years; "
+              "where fewer than five years are available, the number of years it covers is shown. "
               "Δ vs Trough = current TTM minus that trough, in percentage points — how far above "
-              "(or below) the 5-year low it sits. Troughs apply to gross margin and FCF/Sales.*")
+              "(or below) the low it sits. Troughs apply to gross margin and FCF/Sales.*")
     md.append("")
     md.append("| Metric | TTM / Current | 5yr Trough | Δ vs Trough |")
     md.append("|---|---|---|---|")
     gm = ttm.get("gross_margin"); fcfs = ttm.get("fcf_to_sales")
-    md.append(f"| Gross Margin | {f_pct_abs(gm)} | {f_pct_abs(bundle['gm_trough'])} | {f_pp(gm - bundle['gm_trough']) if gm is not None and bundle['gm_trough'] is not None else '-'} |")
-    md.append(f"| FCF / Sales | {f_pct_abs(fcfs)} | {f_pct_abs(bundle['fcfs_trough'])} | {f_pp(fcfs - bundle['fcfs_trough']) if fcfs is not None and bundle['fcfs_trough'] is not None else '-'} |")
+    yrs = lambda k: f" ({bundle[k]} yr{'s' if bundle[k] != 1 else ''})" if bundle["gm_trough" if k == "gm_years" else "fcfs_trough"] is not None and bundle[k] < 5 else ""
+    md.append(f"| Gross Margin | {f_pct_abs(gm)} | {f_pct_abs(bundle['gm_trough'])}{yrs('gm_years')} | {f_pp(gm - bundle['gm_trough']) if gm is not None and bundle['gm_trough'] is not None else '-'} |")
+    md.append(f"| FCF / Sales | {f_pct_abs(fcfs)} | {f_pct_abs(bundle['fcfs_trough'])}{yrs('fcfs_years')} | {f_pp(fcfs - bundle['fcfs_trough']) if fcfs is not None and bundle['fcfs_trough'] is not None else '-'} |")
     md.append(f"| ROIC | {f_pct_abs(ttm.get('roic'))} | — | — |")
+    # Cash runway: years of cash and short-term investments at the current rate of free cash outflow.
+    fcf_t, cash_t = ttm.get("fcf"), ttm.get("cash_sti")
+    runway = (f"{cash_t / -fcf_t:.1f} yrs" if fcf_t is not None and fcf_t < 0 and cash_t is not None
+              else "n/a (FCF positive)" if fcf_t is not None and fcf_t >= 0 else "-")
+    md.append(f"| Cash Runway | {runway} | — | — |")
     md.append(f"| Debt / Sales | {f_pct_abs(ttm.get('debt_to_sales'))} | — | — |")
     md.append("")
@@ -761,5 +820,6 @@
     md.append(quarterly_md)
     md.append("")
-    md.append("---\n*TTM = Trailing Twelve Months. CV = Coefficient of Variation. Accel = pp change in YoY growth.*")
+    md.append("---\n*TTM = Trailing Twelve Months. CV = Coefficient of Variation. Accel = pp change in YoY growth. "
+              "Net Debt = total debt minus cash and short-term investments; a negative figure is net cash. EV/Sales uses the same.*")
     return "\n".join(md)
 
@@ -771,5 +831,5 @@
     def ttm(b, k): return (b["ttm"] or {}).get(k)
     rows = [
-        ("TTM Sales", lambda b: f_b(ttm(b, "revenue"))),
+        ("TTM Sales", lambda b: f_b(ttm(b, "revenue"), b.get("currency"))),
         ("TTM Sales Growth", lambda b: f_pct(b["ttm_yoy"])),
         ("Gross Margin", lambda b: f_pct_abs(ttm(b, "gross_margin"))),
```

## AI Deep Dive/AI Deep Dive README.md

### Change 1: Components > Prompts and instructions

**Before:**

````text
- `AI Data Extraction Prompt.md`: builds `{TICKER}_ai_extracts.md` from the company's fetched files, with three scripts written into the prompt: one that runs the searches and stages the passages, a reader script, and one that applies the removals
````

**After:**

````text
- `AI Data Extraction Prompt.md`: builds `{TICKER}_ai_extracts.md` from the company's fetched files, with three scripts written into the prompt: one that runs the searches and stages the passages, a reader script, and one that applies the removals. It uses the questions under Sessions to decide which passages to keep.
````

### Change 2: Components > Company data

**Before:**

````text
  - key metrics: gross margin and free cash flow to sales against their five-year lows, return on invested capital, and debt to sales
````

**After:**

````text
  - key metrics: gross margin and free cash flow to sales against their five-year lows, return on invested capital, debt to sales, and cash runway
````

### Change 3: Components > Company data

**Before:**

````text
  It also saves everything it fetched as JSON, including the full statements (income statement, balance sheet and cash flow, annual and quarterly), for the company (`{TICKER}_inc_a.json`, `_inc_q`, `_bal_a`, `_bal_q`, `_cf_a`, `_cf_q`) and for the peer (the same names under the peer's ticker). The statements cover ten fiscal years, the last 20 quarters of the income statement, and the last 8 quarters of the balance sheet and cash flow.
````

**After:**

````text
  It also saves everything it fetched as JSON in `data/companies/{TICKER}/raw/`, including the full statements (income statement, balance sheet and cash flow, annual and quarterly), for the company (`{TICKER}_inc_a.json`, `_inc_q`, `_bal_a`, `_bal_q`, `_cf_a`, `_cf_q`) and for the peer (the same names under the peer's ticker). The statements cover ten fiscal years, the last 20 quarters of the income statement, and the last 8 quarters of the balance sheet and cash flow.
````

### Change 4: Components > Company data

**Before:**

````text
  The model then reads every passage and removes those that don't help explain how the company is involved in AI, what drives its growth, what holds it back, or how it invests and pays for it. It also removes exact duplicates. Each passage keeps a tag that names its source file, the searches that found it and the terms that matched.
````

**After:**

````text
  The model then reads every passage and removes those that don't help explain how the company is involved in AI, what drives its growth, what holds it back, or how it invests and pays for it. It also removes duplicates. Each passage keeps a tag that names its source file, the searches that found it and the terms that matched.
````

### Change 5: Components > Output file

**Before:**

````text
- `{TICKER} AI Deep Dive {MM-DD-YY}.md`, in `analysis/stock analysis/`, where `{MM-DD-YY}` is the date `deep_dive_setup.py` creates it. It has a Summary header followed by a header for each of the 13 questions. Each session writes its answers under its questions' headers, and the wrap-up session writes the Summary last.
````

**After:**

````text
- `{TICKER} AI Deep Dive {MM-DD-YY}.md`, where `{MM-DD-YY}` is the date `deep_dive_setup.py` creates it. It has a Summary header followed by a header for each of the 13 questions. Each session writes its answers under its questions' headers, and the wrap-up session writes the Summary last.
````

### Change 6: Sessions > Valuation

**Before:**

````text
   - If the company's margins are far above its own history, what would its multiples be if margins fell back to normal?
````

**After:**

````text
   - If the company's margins are far from their usual level, based on its own history, what would its multiples be at normal margins?
````

## AI Watchlist/AI Watchlist Shared Instructions.md

### Change 1: top of file

**Before:**

*(nothing: new text added)*

**After:**

````text
# AI Watchlist Shared Instructions
````

### Change 2: top of file

**Before:**

*(nothing: new text added)*

**After:**

````text
Every read in `Refresh Prompts.md` reads this file in full before its own prompt. This file holds what applies to every read; each read's prompt holds what applies only to that read. It does not apply to `Prioritization Prompt.md`, which is self-contained.

## Purpose

The watchlist screens publicly traded AI companies. Each read answers one question about one company from a small set of inputs, and the reads build toward the Overall case. Everything revolves around growth: how much is expected, and how much of it the price already pays for. Describe the evidence fairly, without leaning pessimistic.

## Reading files

- Read only the inputs your read lists, each in full. Read the full statements only when a figure needs explaining.
- Read every file through the reader script below, including the read's table and the context files. Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep`, or `ls` on any file you read. The reader prints one numbered chunk of a file at a time, and every line carries its real line number.
- Run the script exactly as written, as a single inline command, every time. Paste it into the command itself. Do not save it to a file (including `/tmp`), do not run a saved copy from an earlier run, and do not edit it. The only things you supply are the file path and the chunk number.
- Run it as `python3 - "<path>" <chunk number> <<'PY'`, starting at chunk 1 and continuing in sequence. Each chunk’s header says which chunk it is and how many there are in total. Never assume a chunk’s contents or skip ahead; read every chunk through the last one, the one marked “end of file.” Truncation is not allowed.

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

## Sources

- The figures come from an API and can be wrong. Flag anything that looks strange. Where your read lists the full statements, check the figure against them and say what you found.
- A dash means the figure is not available, not zero. Say so where it matters.
- The inputs are a selection, not everything the company publishes. Never say the company does not disclose something because it is not in the inputs; where it needs saying, say it was not found in the inputs.
- Where the inputs are thin or conflict, say so. When two sources disagree, name both and show each figure.

## Judgment

- One quarter, one figure, or one source is a signal, not a trend.
- Size your confidence to the evidence. Say what a conclusion rests on. Avoid absolute language ("clearly", "certainly", "will") unless the data leaves no room for doubt, and don't hedge everything equally; save the doubt for where it actually exists.

## Writing

- Write in complete sentences, without a summary rating or label.
- Use specific figures to support the point, not replace it. Choose the figures that most prove the point, not every figure available. Data is evidence, not a conclusion.
- Don't restate the same point more than once.
- Spend words where they matter most: give major items real depth and minor ones less. If closing a gap needs disproportionate digging, move on.
- Do not compare the company with others.

## Writing into the tables

- Every read is written into the company's row in that read's table in `AI Watchlist/scratch/`, with paragraphs separated by `<br><br>`.
- Do not use the `|` character in a cell.
- Never edit `Full Profiles.md` directly.
````
