# Prompt Review Working

Comparing the watchlist's prompts with the deep dive's, one read at a time, and saving every change the user approves. Delete this file when the review is done.

## Where things stand (read this first)

- **Piece 1 is done and approved.** Pieces 2 to 6 are still to do (see Pieces, below).
- **Edits E1 to E15 are applied** on the working branch, not on main, and checked: only the approved passages changed. `Prompt Edits Before and After.md` shows each one; delete it when the review is done. They're kept below as a record.
- **Piece 2 (Financial status) is applied** on the branch: the customer-deposits filing search (watchlist, plus "customer advances" in deep dive extraction search 8), CapEx/D&A as a watchlist figure with the deep dive's guidance word for word, the five-year-low sentence in five places ("show how today's margin compares with a longer history and whether the five-year low was unusually low or high"), and `numbers.py` showing the currency code on statement amounts for non-USD reporters, with the deep dive's currency note to match.
- **Next step:** the user has one more point to raise; then piece 3. Nothing goes to main until the user says so.
- **numbers.py fixes applied** (deep dive data): EV/sales and GAAP P/E in USD (GAAP P/E is now market cap / TTM net income, as in the watchlist), half-yearly TTM, the number of years shown when a trough covers fewer than five, and Debt / OCF blank when OCF is negative. The deep dive's Debt / OCF and GAAP P/E sentences now match.
- **Cash and short-term investments: applied.** The deep dive's net debt, EV and ROIC now count both, as the watchlist does, with Cash and Short-Term Investments shown as separate rows and a note in Financial status. ROIC keeps subtracting short-term investments (the user deferred to Claude; it is the standard measure). The watchlist's net debt figure now shows the split too, with the same note in its Financial status.
- **For piece 3:** raise OCF / Net Income there: inflated earnings make P/E look cheap.
- **Held:** items that are approved in principle but need a script change or a later piece first (see Held, below).

## The user's working rules

- The user approves every change. Nothing is edited without approval, and nothing goes to main until the user says so.
- Reread in full every file a message relies on. Never rely on a summary or an earlier read.
- Show every draft in full. No shorthand such as "(unchanged)".
- Don't cut, condense or reword for its own sake. Change wording only where it adds clarity, accuracy or a missing check.
- Rework whole bullets or sections. Never splice in a sentence and hope it works. Don't be overly prescriptive: tell the model where to look and how, not every case.
- One piece at a time, and say clearly what's done and what's next.
- Answer the self-checks (below) at the end of every message, with the edits needed to pass any that fail.
- Use file names, not paths, unless a script needs the path or two files share a name.
- The watchlist is the lightweight version (20 to 50 companies per run). It leans toward potential growth, with financial status and valuation as a sanity check, and must not be skewed pessimistic. The deep dive's job is to test whether the growth is real.

## Scope and approach

- **Files compared:** watchlist: `Refresh Prompts.md` and `Prioritization Prompt.md`; deep dive: `Deep Dive Prompts.md` and `AI Deep Dive Shared Instructions.md`.
- **Topic by topic,** not line by line: AI role, current growth, potential growth, downside, financial status, valuation, the verdict, and the rules that apply throughout. For each topic: what the best guidance is, and whether each workflow has it.
- **Anything can change,** including the watchlist's filing searches, the figures its scripts compute and the inputs each read gets. The question is whether a change is worth it and feasible.
- **Feasible for the watchlist** means cheap across 20 to 50 companies: numbers from the statements, data already in the inputs, or a narrow new search tested first. Not transcripts or long reading.
- **Same idea, same wording,** unless the data differs.
- **Rework whole bullets or sections,** covering both sides, never a sentence spliced in.

## Self-checks, answered at the end of every message

1. **Reread:** did I reread in full every file this message relies on?
2. **Scope:** did I stay within what was asked, edit nothing that wasn't approved, and offer anything else as a suggestion?
3. **Feasibility:** can every watchlist proposal be done cheaply with its data, or with a named change worth making? Did I rule anything out only because it would need a change?
4. **Whole units:** is every proposal a full draft of the reworked bullet or section, with both sides where there are two?
5. **Consistency:** where both workflows make the same point, did I propose one wording, or give the reason they differ?
6. **Value:** does every change add clarity, accuracy or a missing check, rather than rewording or cutting for its own sake?
7. **Status:** did I say clearly what is done, what is saved, what is on main and what is next?

Each answer ends with the edits this message would need to pass any check it fails.

## Applied (record)

Apply in this order. Each find text was checked against the current files, and the whole set was checked to apply cleanly in this order. Item numbers are the ones used in discussion. Each find and replace text is everything inside its code block, blank lines included: where a block ends in blank lines, they are part of the text. E9 was applied separately (see below). Item 12 is held (see Held), so there is no E12.

### E1 (item 1). Watchlist Current growth: where the growth comes from

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
Where revenue by segment is given, say which segments are driving the growth, noting that these figures are for the latest fiscal year and can lag the quarterly figures.
```

**Replace with:**

```text
Where revenue by segment is given, say which segments are driving the growth, noting that these figures are for the latest fiscal year and can lag the quarterly figures.

Where the full statements show that part of the growth comes from an acquisition, or from an easy comparison with a weak period a year earlier, say so.
```

### E2a (item 2). Watchlist Current growth: checking the five-year low

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
and that it may be temporary if prices fall back. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof.
```

**Replace with:**

```text
and that it may be temporary if prices fall back. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, show whether that year was unusually weak.
```

### E2b (item 2). Watchlist Financial status: checking the five-year low

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
so treat a large gap as a possible sign, not proof. A negative figure means margins are below every recent yearly level.
```

**Replace with:**

```text
so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, show whether that year was unusually weak. A negative figure means margins are below every recent yearly level.
```

### E3 (item 3). Watchlist Current growth, Potential growth and Overall case: the growth mistake (replace all 3 occurrences)

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 3.

**Find:**

```text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
```

**Replace with:**

```text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
```

### E4 (item 4). Watchlist Valuation: the news

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
show how far the price has already moved, and News Sentiment shows why.
```

**Replace with:**

```text
show how far the price has already moved, and News Sentiment gives the market's explanation, which is not necessarily the cause.
```

### E5 (item 5). Watchlist AI Role: sub-sectors from what the company sells

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
Start from the current sub-sectors, then add, drop or keep each based on the description and the news.
```

**Replace with:**

```text
Start from the current sub-sectors, then add, drop or keep each based on what the company sells, as the description, the filing passages and the news show it, not on how often it mentions AI.
```

### E6 (item 6). Watchlist AI Role: businesses outside AI

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
partners or market share), include it. Do not comment on what the inputs leave out.
```

**Replace with:**

```text
partners or market share), include it. Where the inputs show businesses outside AI, say what they are and how large they are. Do not comment on what the inputs leave out.
```

### E7 (item 7). Watchlist AI Role: a Common mistakes section, before its Rules

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Where the inputs are thin or conflict, say so.
```

**Replace with:**

```text
### Common mistakes to avoid
- Taking Revenue by segment as the whole business when it is marked incomplete. The note says what share of total revenue the listed segments cover; say so, and do not treat the missing part as zero.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Where the inputs are thin or conflict, say so.
```

### E8 (item 8). Watchlist Current growth: two rules

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
```

**Replace with:**

```text
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent; one quarter is a signal, not a trend. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
```

### E10 (item 10). Watchlist Potential growth: backlog cancelled or delayed

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
how much converts within a year and whether it can be cancelled.
```

**Replace with:**

```text
how much converts within a year and whether it can be cancelled or delayed.
```

### E11a (item 11). Prioritization: the growth mistake

**File:** `AI Watchlist/Prioritization Prompt.md`. **Occurrences of the find text:** 1.

**Find:**

```text
- Treating a slowdown as weakness without looking at the level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
```

**Replace with:**

```text
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
```

### E11b (item 11). Prioritization: the kind-of-business multiple, worded as in watchlist Valuation

**File:** `AI Watchlist/Prioritization Prompt.md`. **Occurrences of the find text:** 1.

**Find:**

```text
- Treating a multiple as high or low without regard to the kind of business.
```

**Replace with:**

```text
- Judging a multiple without regard to the kind of business.
```

### E13 (item 13). Deep dive Wrap-up: replace the whole Considerations section (it runs to the end of the file)

**File:** `AI Deep Dive/Deep Dive Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
### Considerations
- Read the earlier answers together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several answers, but it is one concern.
- The market's view can feed back into the business. Where the price has fallen far or stayed low, or the press is harsh, look for signs that raising money has become harder or costlier, or that the company has changed its plans: investment delayed, or shares sold at a low price. Where the price has run up, look for the opposite: shares sold or acquisitions paid for in stock while the price is high. This matters most for a company that relies on outside money to fund its growth.
```

**Replace with:**

```text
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
```

### E14a (item 14). Watchlist Overall case: remove the paragraph from the body (it moves to Considerations)

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
Read the three together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.


```

**Replace with:**

*(nothing: delete the text above)*

### E14b (item 14). Watchlist Overall case: add a Considerations section after Output

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
### Output
Write **Overall case** into the company's row in `AI Watchlist/scratch/Overall case.md`: three paragraphs, about 200-300 words in all: the case for, the case against, and what it hinges on.

### Common mistakes to avoid

```

**Replace with:**

```text
### Output
Write **Overall case** into the company's row in `AI Watchlist/scratch/Overall case.md`: three paragraphs, about 200-300 words in all: the case for, the case against, and what it hinges on.

### Considerations
- Read Potential growth, Valuation and Financial status together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
- Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.

### Common mistakes to avoid

```

### E14c (item 14). Watchlist Overall case: add the digital-timing mistake after the acquisitions mistake

**File:** `AI Watchlist/Refresh Prompts.md`. **Occurrences of the find text:** 1.

**Find:**

```text
- Excluding a company for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.

### Rules
- Base the read on the three input reads.
```

**Replace with:**

```text
- Excluding a company for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.

### Rules
- Base the read on the three input reads.
```

### E15 (README fix agreed at the start of the review). Watchlist README: the Origin field

**File:** `AI Watchlist/AI Watchlist README.md`. **Occurrences of the find text:** 1.

**Find:**

```text
How the company entered the watchlist, before tiering.
```

**Replace with:**

```text
How the company entered the watchlist in the first run.
```

### E9 (item 9). Watchlist AI Role and Potential growth: management's guidance (applied)

No new inputs and no script change; the user ruled out adding inputs to reads. AI Role, which already gets News AI and the filing passages, reports the guidance; Potential growth picks it up from AI Role.

- **AI Role bullet:** after "Where the inputs show businesses outside AI, say what they are and how large they are." add "Where News AI or the filing passages report management's guidance, say what it is and over what period."
- **Potential growth, backlog paragraph:** after "whether it can be cancelled or delayed." add "Where AI Role or the filing passages report management's guidance, say what it is and over what period."

## Held

- **Item 2, watchlist Valuation.** The watchlist's Valuation margins paragraph has no "treat a large gap as a possible sign, not proof" sentence to anchor the statements check. Settle it in piece 3, together with the margins point.
- **Item 11, deep dive part.** The deep dive's Valuation consideration ("Multiples differ by the kind of business, so a multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.") should match the watchlist wording ("Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other."). The exact consideration wording isn't drafted yet; settle it in piece 3.

## Decided against

- **A demand-side downside read in the watchlist.** The user deliberately left it out so the watchlist doesn't lean pessimistic. An earlier version had a downturn read, which was removed. The watchlist's downside rests on financial status and valuation; the deep dive's rests largely on `AI Scenarios.md`, which the watchlist doesn't read. Could be reconsidered later.
- **The "timelines and growth claims" mistake in the watchlist.** It would skew the watchlist pessimistic.
- **An edge that's hard to copy, in watchlist AI Role:** the data is too thin to judge a moat without guessing.
- **Plain English for a reader with little finance background, in the watchlist reads:** the user said no.
- **Opening with "No single figure answers it alone", in the deep dive's Financial status and Valuation:** not needed.
- **Rewriting the margins bullets as I drafted them:** rejected as long and confusing. The margins point is redone in piece 3.

## Pieces

Each piece compares one read with its counterpart and covers only the differences that add real value, in both directions: what the deep dive has that the watchlist should get, and the reverse. Either side can gain a Considerations or Common mistakes section. Where the same idea appears in both, use the deep dive's wording, since it is the later framing; what only the watchlist has moves over word for word. Shared wording is worth having, but not essential where both already work the same way.

1. **Done (items 13 and 14).** Overall case and the deep dive wrap-up.
2. **Financial status and Financial status.** The user's main focus next. Both have the same data, but the deep dive's guidance is much richer. Decide which of its figures, guidance and considerations would add real value to the watchlist's lightweight check, so it doesn't let in or keep out companies wrongly, without bloating it. Includes CapEx/D&A (item 12) and the customer-deposits search test.
3. **Valuation and Valuation,** including the margins point (the same core in both, worded concisely; in the deep dive a consideration, in the watchlist a step), item 2 for Valuation, and item 11's deep dive wording.
4. **Growth and Current growth plus Potential growth.**
5. **AI role and AI Role.**
6. **Whether the watchlist needs its own shared instructions,** decided last, once the pieces show what every read has in common.

## Notes for the later pieces

- **What each workflow gets.** From the two READMEs:
  - **The same in both:** the FMP statements (10 years annual, 20 quarters of income statement, 8 quarters of balance sheet and cash flow), revenue by segment for two years, the profile description, quote, market cap and the 52-week high, three months of FMP news, and the latest 10-K (or 20-F/40-F) and 10-Q.
  - **Only the deep dive has:** the two earnings call transcripts; the filings searched in depth (25 searches over the full texts, against the watchlist's four: own sub-sectors, customer concentration, shortage/pricing/backlog, AI investments); Perigon news on top of FMP's; analyst ratings; executives and insider trading; a peer's figures; the 8-K report; adjusted P/E; 24 months of prices; and more computed figures (ROIC, debt to sales and others).
  - **Only the watchlist computes:** a 1-year price change, and EV/sales and P/E in USD.
- **Wording that should match where the idea is the same.** The user wants the wording literally the same unless a difference is necessary. To resolve in the pieces where each appears:
  - Debt / OCF when OCF is negative (watchlist: "cannot be calculated"; deep dive: "shows a negative figure that has no meaning")
  - one P/E against two
  - the currency notes
  - the margins point
  - thin coverage: the deep dive's AI role and Growth sessions use the short version; align them with the long version used in the verdict prompts

  For each, decide whether to align the wording only, or the data too.
- **Customer-deposits test (piece 2).** Before proposing a watchlist filing search for customer deposits or advance payments, test narrow terms ("customer deposits", "customer advances", "advance payments from customers"; not "contract liabilities") on the companies we have data for. The user expects boilerplate and is wary of bloating a 30-company run; the deep dive can absorb more.
- **Background knowledge.** The deep dive's Shared Instructions say to keep the "(background knowledge)" marking when using an earlier answer. In the watchlist only the Overall case says so; Potential growth and Valuation, which also build on earlier reads, don't. Decide in piece 6.
- **The wrap-up doesn't redo the analysis.** It combines the earlier answers into the verdict, the same job as the Overall case, which is why both now carry the same guards against skewing the verdict.
