# Prompt Review Working

Comparing the watchlist's prompts with the deep dive's, one read at a time, and saving every change the user approves. Delete this file when the review is done.

## Where things stand (read this first)

- **Piece 1 (Overall case and wrap-up) is done** and applied, with the earlier items 1 to 15 and item 9. Record: "Applied (record)" below.
- **Piece 2 (Financial status): all agreed changes applied and tested** on the branch (record: "Piece 2 record" below), including the metrics and guidance comparison the user asked for (cash runway added; other deep dive metrics left out with reasons). **The user approved all piece 2 changes; piece 2 is complete.**
- **Piece 3 (Valuation): approved edits applied** (record: "Piece 3 record" below). The reliability review found two more items (6 and 7), both applied. **The user confirmed piece 3 is complete.**
- **Piece 4 (Growth) is complete** (record: "Piece 4 record" below). **Piece 5 (AI role) is complete** (record below). **Piece 6 (shared instructions) is complete** (record below). **Piece 7 (README review) is complete** (record below). Next: the user reviews the tracker; push to main only when told; then delete this doc and the tracker.
- **Nothing is on main.** The branch is `claude/blissful-pascal-z15w4b`. Push to main (`git push origin HEAD:main`) only when the user says so.
- **`Prompt Edits Before and After.md`** shows every change on the branch against main, file by file, for the user's final review. Regenerate it after further changes (compare each file on `origin/main` with the branch). Delete it and this doc when the review is done.
- **Open items:** see Held and Notes for the later pieces.

## The user's working rules

- The user approves every change. Nothing is edited without approval, and nothing goes to main until the user says so.
- Reread in full every file a message relies on. Never rely on a summary or an earlier read.
- Show every draft in full. No shorthand such as "(unchanged)".
- Don't cut, condense or reword for its own sake. Change wording only where it adds clarity, accuracy or a missing check.
- Rework whole bullets or sections. Never splice in a sentence and hope it works. Don't be overly prescriptive: tell the model where to look and how, not every case.
- One piece at a time, and say clearly what's done and what's next.
- Answer the self-checks (below) at the end of every message, with the edits needed to pass any that fail.
- Use file names, not paths, unless a script needs the path or two files share a name.
- **Lead every message with what's needed from the user:** the biggest action items, questions, gaps and issues first; then what was done. Never bury a problem found along the way at the end.
- **Propose anything that isn't working, in either workflow,** even if it wasn't asked about, and say which workflow does it better. Use common sense.
- **Inputs:** adding a new document or input to a read is off the table. Adding a figure (a metric or column) to an existing table is fine if it's worth it.
- **Scripts may change** as long as each change is necessary, is only what was agreed, and is tested and shown to work.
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

## Piece 2 record (Financial status), applied on the branch

All tested on real data. Watchlist = `Refresh Prompts.md` and its scripts; deep dive = `Deep Dive Prompts.md` and `scripts/stock scripts/numbers.py` (which builds the numbers section of the deep dive's data summary, and is shared with the older stock workflow).

1. **Customer deposits.** Test on CLS, FN, JBL, SANM: FMP shows deferred revenue of 0 for Celestica ($481M customer deposits in the filings) and Fabrinet ($58.8M advance payments); Sanmina's $944M is captured; Jabil has none. Cost about 300 words per filing on average.
   - `watchlist_filings.py`: new always-on search "Customer deposits": `customer (cash )?deposits|customer advances?|advances? from customers|advance payments?`, window 250; docstring updated.
   - Watchlist Financial status, prepayments bullet, new last sentence: "Deferred revenue in the full statements can be missing or wrong, so customer deposits or advance payments in the filing passages are worth checking too."
   - Deep dive `AI Data Extraction Prompt.md`, search 8: added `customer advances?|advances? from customers`.
   - Watchlist README: the search is listed.
2. **CapEx/D&A in the watchlist.** `watchlist_numbers.py` computes it (TTM capital spending / depreciation and amortization, shown as a percentage); `watchlist_refresh.py` adds "CapEx / D&A" to Financial status's inputs; the prompt gets a new step after "Then see how much of it goes back into the business", with the bold lead "Then see whether it is investing to grow or to maintain." and the deep dive's CapEx/D&A consideration word for word; the Inputs line lists it; README updated.
3. **Five-year-low sentence, same in five places** (watchlist Current growth and Financial status; deep dive Growth, Financial status and Valuation): "The full statements, which go back about ten years, show how today's margin compares with a longer history and whether the five-year low was unusually low or high." (In deep dive Valuation: "Where the gap is large, the full statements show how today's margin compares with a longer history and whether the five-year low was unusually low or high.")
4. **Currency labels in `numbers.py`.** Statement amounts show the reporting currency code for non-USD reporters (e.g. "39.47B EUR", "Revenue (B TWD)"); USD reporters unchanged; prices stay in USD. Deep dive Financial status note: "Amounts from the financial statements are in the company's reporting currency, shown by its currency code (for example, 39.47B EUR) where it is not US dollars; do not convert them."
5. **Fixes in `numbers.py`,** each using the watchlist's method, tested against the watchlist's figures on TSM, ASML, BHP, NVDA, CLS, PLUG, CRWV:
   - EV/sales in USD (debt, cash and sales converted with the FMP quote-short rate). TSMC was −0.16, now 11.2.
   - GAAP P/E = market cap / TTM net income, in USD (was price / EPS, which broke for ADRs and non-USD reporters: TSMC 0.7, now 23.1). Deep dive Valuation sentence now: "GAAP P/E is the market cap over the last four quarters' reported net income, both in US dollars, so acquisition costs or one-off charges can push it up."
   - Half-yearly reporters: TTM is the last two half-years (BHP's trailing sales were doubled), acceleration compares like periods, and the report says the company reports half-yearly.
   - A trough covering fewer than five years shows the number of years, e.g. "23.4% (4 yrs)". The watchlist still leaves it blank (its prompts explain the dash).
   - Debt / OCF is blank when OCF is negative. Deep dive sentence now matches the watchlist: "When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question."
   - Script docs (`Stock Scripts Documentation.md`) updated.
6. **Cash and short-term investments.** Short-term investments are mostly bonds and bills; private stakes are not in them (they're long-term assets), though stakes in public companies can be (NVIDIA holds $42.8B of public stock there). Decision: net debt, EV/sales and ROIC count cash plus short-term investments in both workflows, and each workflow shows the split.
   - Deep dive: rows Cash, Short-Term Investments, and "Net Debt: Debt − Cash − ST Inv."; the report says a negative figure is net cash. Alphabet went from $86B net debt to $123B net cash. ROIC rises for cash-rich companies (NVIDIA 82% to 109%); kept, as the standard measure.
   - Watchlist: the figure reads e.g. "net cash 123.2B (USD; cash 56.3B, short-term investments 208.8B)"; the currency rule mentions the split.
   - Note in both Financial status prompts (watchlist: in the debt step, "the figure shows each separately"; deep dive: a Debt consideration, "the detailed financials show each separately"): "Net debt counts cash and short-term investments together, and [the figure / the detailed financials] show[s] each separately. Short-term investments are usually bonds and bills that can be turned into cash quickly, but they can include stakes in public companies, whose value can swing. Where they are large, look at how much of the cushion is cash and how much is short-term investments."
7. **Five-year low with fewer than five years, same in both.** The watchlist now shows the low over the years available, like the deep dive (e.g. "+43.3pp (4 yrs)", was blank). Sentence added in six places (watchlist Current growth, Financial status, Valuation; deep dive Growth, Financial status, Valuation): "Where fewer than five years are available, the figure says how many it covers." Watchlist Current growth rule is now "A dash means the figure is not available, not zero. Say so where it matters." README updated. (The tracker needs regenerating to include this.)
8. **Cash runway: applied and tested** (CoreWeave 0.3 yrs, Plug Power 0.3 yrs, Celestica n/a in both scripts). The user approved it on condition that its limits are documented in the prompts, which they are.
   - **What:** cash and short-term investments ÷ negative TTM free cash flow, in years; "n/a (FCF positive)" when FCF is positive. Why: it separates a cash burner with years of cushion from one that must raise money soon; the watchlist's Financial status table has FCF as a % of sales but not sales, so the model can't work it out from its inputs.
   - **Watchlist:** `watchlist_numbers.py` new row "Cash runway" in the Financial status table; `watchlist_refresh.py` adds "Cash runway" to Financial status's inputs after "Net debt or net cash"; prompt Inputs line lists it; README lists it.
   - **Deep dive:** `numbers.py` new "Cash Runway" row in Key Metrics; script docs updated.
   - **Guidance, same core in both** (watchlist: in the debt step, after "When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question."; deep dive: a Debt consideration after the Debt / OCF bullet, starting "Cash Runway in Key Metrics is..."): "Cash runway is how many years cash and short-term investments would cover the current rate of free cash outflow, where FCF is negative; where FCF is positive it shows n/a. A short runway means the company will need to raise money or slow its investment. For a company investing heavily from strong OCF, raising money is usually a choice rather than a strain; for one with negative OCF, it is a dependence. It assumes the last four quarters' cash outflow continues, which can change quickly in a fast-growing company, and it leaves out credit lines the company has not drawn, so treat it as a rough guide."
   - `Prompt Edits Before and After.md` regenerated to include items 7 and 8.
9. **Left out of the watchlist, with reasons:** OCF / Net Income (raise under P/E in piece 3), interest coverage (Debt / OCF and net cash cover it), ROIC (a deep dive question).

## Piece 3 record (Valuation), applied on the branch

Lessons from this piece (the user's feedback): test every candidate against "is the read misleading or weaker without it?" before drafting; respect the prompt's weighting (EV/sales leads, P/E is secondary); one idea per sentence; check what the user actually said before drafting anything with a history; copying the other workflow's approved wording is often the right answer, not all-or-nothing.

1. **Kind-of-business mistake** (watchlist Valuation Common mistakes, and `Prioritization Prompt.md`): now uses the deep dive's approved wording after the mistake line: "Judging a multiple without regard to the kind of business. A multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction." The deep dive bullet is unchanged (it is the version the user approved earlier). Resolves held item 11.
2. **Watchlist P/E sentence** copied from the deep dive: "P/E is the market cap over the last four quarters' reported (GAAP) net income, both in US dollars, so acquisition costs or one-off charges can push it up." The watchlist keeps one P/E (GAAP); adjusted P/E needs earnings data it doesn't fetch.
3. **OCF / Net Income:** a sub-bullet under the deep dive's P/E bullet only, as nuance within P/E: "OCF / Net Income in the detailed financials checks the earnings behind GAAP P/E. Below 0.8, earnings run well ahead of cash, so the P/E looks cheaper than the business is; above 1.1, costs that use no cash, such as depreciation, may be holding earnings down, so it looks more expensive." Left out of the watchlist: the Valuation read isn't misleading without it, and it would give a secondary figure too much weight.
4. **The margins point, two-way, same core in both** (watchlist step "Then check whether today's margins make the multiples misleading."; deep dive consideration with "The gross margin’s Δ vs Trough in Key Metrics"): margins far from their usual level can mislead either way; what the figure measures; the five-year low may itself be abnormally low or high, so check the ten years of statements. "A low P/E may mean the market is already pricing that fall" was dropped as a separate, one-way idea. Resolves held item 2.
5. **EV/sales label:** `watchlist_numbers.py` definition and `AI Watchlist README.md` now say "minus cash and short-term investments", matching the calculation. Wording only; the archived first-run section is left as it was.
6. **Deep dive question 9's margins sub-question** (prompt and README), now two-way: "If the company's margins are far from their usual level, based on its own history, what would its multiples be at normal margins?"
7. **Watchlist "already priced in" sentence** now uses the deep dive's wording: "When the growth is modest, or is already showing in sales with little more ahead, the same multiple means the price already counts most of that growth."

## Piece 4 record (Growth), applied on the branch

1. **Thin coverage, applied:** watchlist Potential growth (Common mistakes, 2nd bullet) and deep dive Growth (Common mistakes, 5th bullet) now read: "Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information." The deep dive AI role bullet follows in piece 5.
2. **Margins check sentence, applied** (in deep dive Growth the years sentence comes first, as "Where fewer than five years are available, the gross margin’s five-year low says how many it covers."): in watchlist Current growth and Financial status and deep dive Growth and Financial status, replace the "unusually weak year ... unusually low or high" sentences with the Valuation check sentence; the one-way claim in each read stays.
3. **Acceleration: left as is (user's decision).** The watchlist's two acceleration figures come from the screener (`Screener Scripts Documentation.md`) and are year-scale by design; the yearly view matters most for a one-to-two-year horizon. The deep dive also has a recent view (each quarter's YoY growth against the quarter before). The watchlist misses only a turn in the last quarter or two, which the deep dive tests.

## Piece 5 record (AI role), applied on the branch

1. **Thin coverage, applied:** deep dive AI role (Common mistakes, 1st bullet) now has the same reason sentence as the growth prompts.
2. **Incomplete segments, applied:** the deep dive AI role bullet keeps "Take the full segment breakdown from the 10-K and 10-Q passages in the extracts." and adds: "Where they don’t give it, say what share of total revenue the listed segments cover, and do not treat the missing part as zero."
3. **Watchlist filing searches, applied and tested** (`watchlist_filings.py`): renamed to the extraction prompt's names (Processors (Accelerators), Processors (CPUs), Wafers and Advanced Packaging, Memory, Networking, Cooling, Racks and Servers, Power, Electrical Equipment, Data Center Buildout, Models and Inference, Runtime, Data, Tools, Trust; Customer Concentration; Shortage, Pricing, and Backlog; AI Investments; Customer Deposits); vector databases and knowledge graphs moved from Runtime to Data; docstring updated. Targeted terms added: CUDA, ROCm; lithography, EUV, wafer fab equipment, WFE; HBM followed by a number (fix: \bHBM\b missed HBM3E/HBM4), DDR/LPDDR, SSDs, context memory; switch chips/silicon, NICs, DPUs; rectifiers, DC-DC, electrical equipment/infrastructure/contractors, prefabricated electrical/power, backup/standby generators; vector databases, knowledge graphs, data licensing, RAG; agentic commerce, API management, integration platform; secrets management. Left out as filler (each names a company's own core product): fuel cells, PPAs (Bloom +9,500 words), contract manufacturing/EMS/ODM (Celestica +1,341), heat exchangers/chillers/air handlers (Modine +1,734), semiconductor equipment (Applied Materials +582), DSPs (Credo +303); and the data center moratorium/opposition terms (a downside). Tested on 15 companies' cached filings: +0 to +279 words per company; two Micron passages on HBM3E/HBM4 now found.
4. **Broad terms gated, applied and tested** (user chose option 2, with two sentences of leeway): in `watchlist_filings.py`, these count only with AI or data center context within two sentences (GATED/CONTEXT): Power: nuclear, natural gas, geothermal; Memory: DRAM, NAND, SSDs; Processors (Accelerators): GPUs, accelerated computing, semiconductors, chips; Networking: optical, Ethernet; Cooling: thermal management. Context: AI, artificial intelligence, data center, hyperscaler, cloud service provider, generative, inference, large language model/LLM, machine learning. Test on 15 companies: average 10,255 -> 7,761 words, median 6,904 -> 6,525; Constellation 30,022 -> 4,291, Micron -4,381, Bloom -2,703, NVIDIA -2,496; mentions of HBM, AI, data centers, Blackwell, hyperscalers and Microsoft all kept. README filings list notes it. For comparison, watchlist news files average about 2,740 words (15 companies).
5. **Joint venture and non-cancelable narrowed, applied and tested:** "joint venture" (AI Investments) is gated like the broad terms; "non-cancelable" (Shortage, Pricing, and Backlog) now matches only before orders, backlog or commitments ("non-cancel(l)?able (customer )?(orders?|backlog|commitments?)"), so lease wording doesn't match.
6. **Business and Segments search, applied and tested** (user chose to run it for every company): the segment-specific terms of extraction search 1, window 400, added to the always-on searches. AI Role's incomplete-segments mistake now reads: "Taking Revenue by segment as the whole business when it is marked incomplete. Take the full segment breakdown from the filing passages. Where they don't give it, the note says what share of total revenue the listed segments cover; say so, and do not treat the missing part as zero." README filings list adds "Business and segments". Test with items 5 and 6 together, 15 companies: average 7,761 -> 7,191 words, median 6,525 -> 6,387; Celestica +1,018 (16 segment passages; FMP's segments cover 26% of its revenue).
7. **Extraction prompt (deep dive), applied and tested** (`AI Data Extraction Prompt.md`): search 6's "non-cancel(l)?able" now matches only before orders, backlog or commitments, as in the watchlist; search 7's "joint venture" now needs AI, artificial intelligence, data center or hyperscaler wording within 100 characters (the deep dive's own proximity style; its script has no context gate). Test on the fetched files of CLS, FN, JBL and SANM: non-cancelable matches 5/4/4/4 -> 0 (all leases and purchase obligations), joint venture 0/5/0/17 -> 0 (none AI-related). Left as is, with reasons: broad core-business terms (the deep dive reads one company and its model removal step clears excess) and the watchlist's narrower rack/electrical terms (low value).
8. **Piece 5 complete.** All five comparison pieces are done; next is piece 6.

## Piece 6 record (shared instructions), applied on the branch

Decided: a shared instructions file for the seven refresh reads only; `Prioritization Prompt.md` stays self-contained (its own rules and reader script). Rules that would mislead a read (background knowledge and inferences for News; worked-out figures) stay in the reads, not the shared file. The user's rule for removals: take a rule out of a read only where it moved to the shared file more or less verbatim as a standalone rule; where it is part of a larger rule, it stays, and repeating it is fine.

1. **`AI Watchlist Shared Instructions.md` created (item 1, approved):** Purpose; Reading files (with the deep dive's reader script, word for word); Sources (API caveat, dash, inputs are a selection / never "does not disclose", thin or conflicting inputs and two sources disagreeing); Judgment (signal not trend; size confidence); Writing (complete sentences without rating or label; figures support the point; don't restate; spend words where they matter; no comparisons); Writing into the tables. One deep dive sentence trimmed: "note the gap and move on" became "move on", since AI Role says not to comment on what the inputs leave out.
2. **Item 2 applied (`Refresh Prompts.md`):** intro now says every read follows the shared instructions, which also say how reads are written into tables; each of the seven reads opens with "Read `AI Watchlist Shared Instructions.md` in full first. It holds the rules for every read, including the reader script."; standalone rules that moved verbatim were removed (complete sentences and the `|` rule everywhere; AI Role's thin/conflict rule; the API and dash rules in Current growth, Financial status and Valuation; the dash rule in Potential growth; Overall case's standalone "Do not compare"); rules that are part of a larger rule stay (the compound "Do not compare ... and do not assess ..." rules; Current growth's interpreting rule with "one quarter is a signal, not a trend"). The carry-over sentence was added to Potential growth and Valuation.
3. **Item 3 applied (`Prioritization Prompt.md`, self-contained):** the carry-over sentence added to its background-knowledge rule ("Where a read marks a point as background knowledge, keep the marking when you use it."); a new "Reading files" section after Inputs with the reader script word for word (checked by file comparison) and the shared file's reading bullets, the first naming `Full Profiles.md` and adding "A batch of 10 companies can span more than one chunk."
4. **Prioritization left as is (user's decision):** it stays basic. It reads only the finished reads, so it doesn't redo the analysis; its six common mistakes stay because they guard comparisons between companies. Not added: the "read together, count each concern once" paragraph (the Overall case already weighs this) and the digital-later mistake (that bias enters through `AI Scenarios.md` and the sub-sector file, which Prioritization doesn't read).
5. **Item 4 applied (`AI Watchlist README.md`):** the Files list adds the shared instructions ("the rules for every read in `Refresh Prompts.md`, including the reader script for reading files. It does not apply to `Prioritization Prompt.md`, which is self-contained and has its own rules and reader script."); refresh step 2 now starts "Read `AI Watchlist Shared Instructions.md` in full, then run that read's prompt..."; the Prioritization section adds "The prompt is self-contained: `AI Watchlist Shared Instructions.md` does not apply to it."
6. **Piece 6 complete.**

## Held

None.

## Decided against

- **A demand-side downside read in the watchlist.** The user deliberately left it out so the watchlist doesn't lean pessimistic. An earlier version had a downturn read, which was removed. The watchlist's downside rests on financial status and valuation; the deep dive's rests largely on `AI Scenarios.md`, which the watchlist doesn't read. Could be reconsidered later.
- **The "timelines and growth claims" mistake in the watchlist.** It would skew the watchlist pessimistic.
- **An edge that's hard to copy, in watchlist AI Role:** the data is too thin to judge a moat without guessing.
- **Plain English for a reader with little finance background, in the watchlist reads:** the user said no.
- **Opening with "No single figure answers it alone", in the deep dive's Financial status and Valuation:** not needed.
- **Rewriting the margins bullets as I drafted them:** rejected as long and confusing. The margins point was redone in piece 3.
- **OCF / net income in the watchlist** (a Valuation column and step): the read isn't misleading without it (piece 3).

## Pieces

Each piece compares one read with its counterpart and covers only the differences that add real value, in both directions: what the deep dive has that the watchlist should get, and the reverse. Either side can gain a Considerations or Common mistakes section. Where the same idea appears in both, use the deep dive's wording, since it is the later framing; what only the watchlist has moves over word for word. Shared wording is worth having, but not essential where both already work the same way.

1. **Done (items 13 and 14).** Overall case and the deep dive wrap-up.
2. **Done: Financial status and Financial status.** See "Piece 2 record".
3. **Done: Valuation and Valuation.** See "Piece 3 record".
4. **Done: Growth and Current growth plus Potential growth.** See "Piece 4 record".
5. **Done: AI role and AI Role,** including the watchlist's filing searches. See "Piece 5 record".
6. **Done: shared instructions for the watchlist.** See "Piece 6 record".
7. **Next: final README review.** The user wants it holistic, thorough and line by line, for both READMEs. Check `AI Watchlist README.md` and `AI Deep Dive README.md` in full against the final prompts and scripts, for anything stale, missing or inconsistent. READMEs were updated alongside each edit so far; this is the end-to-end check.

## Notes for the later pieces

- **What each workflow gets.** From the two READMEs:
  - **The same in both:** the FMP statements (10 years annual, 20 quarters of income statement, 8 quarters of balance sheet and cash flow), revenue by segment for two years, the profile description, quote, market cap and the 52-week high, three months of FMP news, and the latest 10-K (or 20-F/40-F) and 10-Q.
  - **Only the deep dive has:** the two earnings call transcripts; the filings searched in depth (25 searches over the full texts, against the watchlist's own sub-sector searches plus five always-on searches: business and segments, customer concentration, shortage/pricing/backlog, AI investments, customer deposits); Perigon news on top of FMP's; analyst ratings; executives and insider trading; a peer's figures; the 8-K report; adjusted P/E; 24 months of prices; and more computed figures (ROIC, debt to sales and others).
  - **Only the watchlist computes:** a 1-year price change. (EV/sales and GAAP P/E are now in USD in both.)
- **Wording that should match where the idea is the same.** The user wants the wording literally the same unless a difference is necessary. Resolved in piece 2: Debt / OCF when OCF is negative, the currency notes, cash and short-term investments. Resolved in pieces 3 to 5: P/E, the margins point, the kind-of-business mistake, the priced-in sentence, thin coverage (growth and AI role prompts carry the reason sentence; the verdict prompts keep the long version). Nothing left to resolve.
- **Customer-deposits test: done** (see Piece 2 record, item 1).
- **Background knowledge.** The deep dive's Shared Instructions say to keep the "(background knowledge)" marking when using an earlier answer. In the watchlist only the Overall case says so; Potential growth, Valuation and the Prioritization prompt, which also build on earlier reads, don't. Earlier reads are not background knowledge themselves; the point is only to carry a marking over. Being decided in piece 6.
- **The wrap-up doesn't redo the analysis.** It combines the earlier answers into the verdict, the same job as the Overall case, which is why both now carry the same guards against skewing the verdict.

## Piece 7 record (README review)

**The test for a README (the user's rule):** it documents every component, where it fits and what it does, so that a model starting from scratch can run a task. It is not a list of every instruction. Name files only; use a path only where two files share a name. Anything below the root can move.

**Applied, `AI Watchlist README.md`:**
1. Sub-sectors inputs add "Filing passages (filings)".
2. Current growth: built also from "the full financial statements when a figure needs explaining".
3. Financial status question now uses the prompt's wording: "Can the company keep funding its own growth from the cash its business generates, in good times and in a downturn?"
4. Context files: "draw on", not "drew on".
5. Start step names the data files each fetch script writes: `SYMBOL_numbers.md`, `SYMBOL_figures.json`, `SYMBOL_statements.json`, `SYMBOL_news.md`, `SYMBOL_filings.md`.
6. Run commands give the script name and arguments only, without the folder.
7. Shortlist prompts are named without `prompts/`.
8. The archive is no longer mentioned: the Files line and the whole "Archived fields (first run, November 2026)" section are removed. The `archive/` folder and its files stay: they are the user's reference files from the first run.

**Applied, `AI Deep Dive README.md`:**
1. "It also removes duplicates." (was "exact duplicates").
2. The statements' location is given in full, `data/companies/{TICKER}/raw/`: the one shared-name case, since a company's statement files also appear in other companies' folders when it was fetched as a peer.
3. The output file's folder is no longer named.
4. The extraction prompt's Components entry adds: "It uses the questions under Sessions to decide which passages to keep."

**Dropped:** current sub-sectors as an input (it's an instruction); the incomplete-segment note (too detailed); filing searches using the pre-refresh sub-sectors (rarely matters); the `watchlist_filings.py` docstring wording; the deep dive's script documentation and API keys (too descriptive); the `raw/` and stock-script folder notes (paths). Current holdings in `Watchlist.md` are ignored completely.
