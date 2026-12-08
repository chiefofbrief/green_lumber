# Prompt Edits: Before and After

Each approved edit, showing the original passage and the new one. Generated from the files before and after the edits were applied. Delete this file when the review is done.

## E1 (item 1). Watchlist Current growth: where the growth comes from

**File:** `Refresh Prompts.md`, in Current growth.

**Before:**

````text
Where revenue by segment is given, say which segments are driving the growth, noting that these figures are for the latest fiscal year and can lag the quarterly figures.
````

**After:**

````text
Where revenue by segment is given, say which segments are driving the growth, noting that these figures are for the latest fiscal year and can lag the quarterly figures.

Where the full statements show that part of the growth comes from an acquisition, or from an easy comparison with a weak period a year earlier, say so.
````

## E2a (item 2). Watchlist Current growth: checking the five-year low

**File:** `Refresh Prompts.md`, in Current growth.

**Before:**

````text
- **Gross margin vs 5-yr low:** how far gross margin, what the company keeps from each sale after the direct cost of making it, is above its lowest annual level of the last five years, in percentage points. The current gross margin is the last four quarters (TTM); a negative figure means it is below every yearly level of the last five years. A gap far above history may mean part of the growth is coming from higher prices rather than more volume, and that it may be temporary if prices fall back. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof.
````

**After:**

````text
- **Gross margin vs 5-yr low:** how far gross margin, what the company keeps from each sale after the direct cost of making it, is above its lowest annual level of the last five years, in percentage points. The current gross margin is the last four quarters (TTM); a negative figure means it is below every yearly level of the last five years. A gap far above history may mean part of the growth is coming from higher prices rather than more volume, and that it may be temporary if prices fall back. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, show whether that year was unusually weak.
````

## E2b (item 2). Watchlist Financial status: checking the five-year low

**File:** `Refresh Prompts.md`, in Financial status.

**Before:**

````text
- **Then ask whether today's cash flow rests on temporary margins.** Gross margin vs 5-yr low shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. If it is far above, part of today's cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back. Ask whether it could still afford its current level of investment then. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. A negative figure means margins are below every recent yearly level.
````

**After:**

````text
- **Then ask whether today's cash flow rests on temporary margins.** Gross margin vs 5-yr low shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. If it is far above, part of today's cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back. Ask whether it could still afford its current level of investment then. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, show whether that year was unusually weak. A negative figure means margins are below every recent yearly level.
````

## E3 (item 3). Watchlist Current growth, Potential growth and Overall case: the growth mistake (replace all 3 occurrences)

**File:** `Refresh Prompts.md`. Changed in 3 places: Current growth, Potential growth, Overall case.

**Before:**

````text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
````

**After:**

````text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
````

## E4 (item 4). Watchlist Valuation: the news

**File:** `Refresh Prompts.md`, in Valuation.

**Before:**

````text
**Then look at how the market got here.** The 1-year price change and the distance from the 52-week high show how far the price has already moved, and News Sentiment shows why. Read together with the growth, they show whether a move reflects mood or a real change in the business:
````

**After:**

````text
**Then look at how the market got here.** The 1-year price change and the distance from the 52-week high show how far the price has already moved, and News Sentiment gives the market's explanation, which is not necessarily the cause. Read together with the growth, they show whether a move reflects mood or a real change in the business:
````

## E5 (item 5). Watchlist AI Role: sub-sectors from what the company sells

**File:** `Refresh Prompts.md`, in AI Role.

**Before:**

````text
- **Sub-sectors:** the sub-sectors from `AI Sub-Sectors.md` the company belongs to, as a plain comma-separated list using these names: networking, power, electrical, wafers, cooling, data, trust, runtime, processors, racks, memory, tools. Start from the current sub-sectors, then add, drop or keep each based on the description and the news. No tiers. If none fit, write "none".
````

**After:**

````text
- **Sub-sectors:** the sub-sectors from `AI Sub-Sectors.md` the company belongs to, as a plain comma-separated list using these names: networking, power, electrical, wafers, cooling, data, trust, runtime, processors, racks, memory, tools. Start from the current sub-sectors, then add, drop or keep each based on what the company sells, as the description, the filing passages and the news show it, not on how often it mentions AI. No tiers. If none fit, write "none".
````

## E6 (item 6). Watchlist AI Role: businesses outside AI

**File:** `Refresh Prompts.md`, in AI Role.

**Before:**

````text
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Do not comment on what the inputs leave out.
````

**After:**

````text
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Where the inputs show businesses outside AI, say what they are and how large they are. Do not comment on what the inputs leave out.
````

## E7 (item 7). Watchlist AI Role: a Common mistakes section, before its Rules

**File:** `Refresh Prompts.md`, in AI Role.

**Before:**

````text
### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Where the inputs are thin or conflict, say so.
````

**After:**

````text
### Common mistakes to avoid
- Taking Revenue by segment as the whole business when it is marked incomplete. The note says what share of total revenue the listed segments cover; say so, and do not treat the missing part as zero.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Where the inputs are thin or conflict, say so.
````

## E8 (item 8). Watchlist Current growth: two rules

**File:** `Refresh Prompts.md`, in Current growth.

**Before:**

````text
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
````

**After:**

````text
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent; one quarter is a signal, not a trend. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
````

## E9 (item 9). Watchlist AI Role and Potential growth: management's guidance

**File:** `Refresh Prompts.md`, in AI Role.

**Before:**

````text
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Where the inputs show businesses outside AI, say what they are and how large they are. Do not comment on what the inputs leave out.
````

**After:**

````text
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Where the inputs show businesses outside AI, say what they are and how large they are. Where News AI or the filing passages report management's guidance, say what it is and over what period. Do not comment on what the inputs leave out.
````

**File:** `Refresh Prompts.md`, in Potential growth.

**Before:**

````text
The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled or delayed.
````

**After:**

````text
The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled or delayed. Where AI Role or the filing passages report management's guidance, say what it is and over what period.
````

## E10 (item 10). Watchlist Potential growth: backlog cancelled or delayed

**File:** `Refresh Prompts.md`, in Potential growth.

**Before:**

````text
The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled.
````

**After:**

````text
The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled or delayed.
````

## E11a (item 11). Prioritization: the growth mistake

**File:** `Prioritization Prompt.md`, in Prioritization.

**Before:**

````text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
````

**After:**

````text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
````

## E11b (item 11). Prioritization: the kind-of-business multiple, worded as in watchlist Valuation

**File:** `Prioritization Prompt.md`, in Prioritization.

**Before:**

````text
- Treating a multiple as high or low without regard to the kind of business. Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other.
````

**After:**

````text
- Judging a multiple without regard to the kind of business. Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other.
````

## E13 (item 13). Deep dive Wrap-up: replace the whole Considerations section (it runs to the end of the file)

**File:** `Deep Dive Prompts.md`, in Wrap-up.

**Before:**

````text
### Considerations
- Read the earlier answers together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several answers, but it is one concern.
- The market's view can feed back into the business. Where the price has fallen far or stayed low, or the press is harsh, look for signs that raising money has become harder or costlier, or that the company has changed its plans: investment delayed, or shares sold at a low price. Where the price has run up, look for the opposite: shares sold or acquisitions paid for in stock while the price is high. This matters most for a company that relies on outside money to fund its growth.
````

**After:**

````text
### Considerations
- Read the earlier answers together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several answers, but it is one concern.
- Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the answers suggest; or growth not yet visible that the answers give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.
- The market's view can feed back into the business. Where the price has fallen far or stayed low, or the press is harsh, look for signs that raising money has become harder or costlier, or that the company has changed its plans: investment delayed, or shares sold at a low price. Where the price has run up, look for the opposite: shares sold or acquisitions paid for in stock while the price is high. This matters most for a company that relies on outside money to fund its growth.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. The answers draw on three months of news, which covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information; judge it on growth, price and staying power.
- Holding concentration against a company. A small company growing fast usually depends on one product or a few customers; that is how it grows. It is a risk the price should compensate for, not a reason to hold it back.
- Marking a company down for stock pay alone. Stock pay is a real cost to set against the growth; it decides the verdict only when it overwhelms free cash flow and the growth does not cover it.
- Marking a company down for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.
- Taking the timelines and growth claims you read at face value. New technology attracts optimism, and companies, news, and analysts tend to run ahead of what has actually been built. Treat them as optimistic until the numbers back them.
````

## E14a (item 14). Watchlist Overall case: remove the paragraph from the body (it moves to Considerations)

**File:** `Refresh Prompts.md`, in Overall case.

**Before:**

````text
Read the three together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
````

**After:**

*(deleted)*

## E14b (item 14). Watchlist Overall case: add a Considerations section after Output

**File:** `Refresh Prompts.md`, in Overall case.

**Before:**

````text
### Output
Write **Overall case** into the company's row in `AI Watchlist/scratch/Overall case.md`: three paragraphs, about 200-300 words in all: the case for, the case against, and what it hinges on.

### Common mistakes to avoid
````

**After:**

````text
### Output
Write **Overall case** into the company's row in `AI Watchlist/scratch/Overall case.md`: three paragraphs, about 200-300 words in all: the case for, the case against, and what it hinges on.

### Considerations
- Read Potential growth, Valuation and Financial status together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
- Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.

### Common mistakes to avoid
````

## E14c (item 14). Watchlist Overall case: add the digital-timing mistake after the acquisitions mistake

**File:** `Refresh Prompts.md`, in Overall case.

**Before:**

````text
- Excluding a company for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.

### Rules
- Base the read on the three input reads. Do not redo them; mark any inference as an inference.
````

**After:**

````text
- Excluding a company for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.

### Rules
- Base the read on the three input reads. Do not redo them; mark any inference as an inference.
````

## E15 (README fix agreed at the start of the review). Watchlist README: the Origin field

**File:** `AI Watchlist README.md`, in Watchlist.

**Before:**

````text
How the company entered the watchlist, before tiering. A record, not a judgment of quality.
````

**After:**

````text
How the company entered the watchlist in the first run. A record, not a judgment of quality.
````
