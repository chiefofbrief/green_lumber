# AI Deep Dive Prompts

The prompts for a deep dive, one per session, in the order they run. `AI Deep Dive README.md` says how to run them. Every session reads `AI Deep Dive Shared Instructions.md` in full before its prompt.

---

## AI role

This session answers question 1 of a deep dive on {TICKER}: what the company does and its role in AI. The answer goes in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `AI Sub-Sectors.md` — The AI sub-sectors: what each covers and the kinds of companies in it, where its growth is, and what could hold it back. Use it to place the company in its sub-sectors. It is context, not data about the company.
- `{TICKER}_ai_extracts.md` — Verbatim passages from the company’s fetched files, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials, peer comparison), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

### Question

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors, and what gives it an edge there that would be hard to copy, such as low costs, scarce IP, real distribution, or a strong brand?
   - How much of the business is AI, and is AI core to its products and growth or an add-on? If not disclosed, say so.
   - What are its businesses outside AI, how large are they, and what drives their demand?

### Output

The output file already has a header for question 1. Write the answer under it. When you finish, commit the output file and push it to the main branch.

### Common mistakes to avoid
- Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information.
- Taking the segment table in the data summary as complete when it is marked incomplete. Take the full segment breakdown from the 10-K and 10-Q passages in the extracts. Where they don’t give it, say what share of total revenue the listed segments cover, and do not treat the missing part as zero.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.

---

## Growth

This session answers questions 2 to 4 of a deep dive on {TICKER}: how fast sales are growing now, how much they could grow over the next one to two years, and what could hold that growth back. The answers go in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `{OUTPUT_FILE}` — The answer to question 1, on what the company does and its role in AI. Build on it instead of restating it.
- `AI Sub-Sectors.md` — The AI sub-sectors: what each covers and the kinds of companies in it, where its growth is (Upside), and what could hold it back (How the downsides apply, and any downside specific to it). It is context, not data about the company.
- `{TICKER}_ai_extracts.md` — Verbatim passages from the company’s fetched files, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials, peer comparison), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

Read this one only after the answers to questions 2 and 3 are written, before you start question 4, so the pessimistic scenario does not color the upside:
- `AI Scenarios.md` — Two scenarios for the AI buildout over the next one to two years, base and pessimistic: what each assumes, how each sub-sector is likely to fare in it, and the considerations for judging a company in each. It is context, not data about the company.

**Available.** You do not have to read these. Read one, in full through the reader script, only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly: `{TICKER}_inc_a.json`, `{TICKER}_inc_q.json`, `{TICKER}_bal_a.json`, `{TICKER}_bal_q.json`, `{TICKER}_cf_a.json`, `{TICKER}_cf_q.json`.

### Questions

2. How fast are sales growing now, and is the pace speeding up or slowing down?
   - What is the annual growth rate, and is it speeding up or slowing down?
   - What is the quarterly growth rate, and is it speeding up or slowing down? Does it agree with the annual picture?
   - Which segments are driving the growth, and how much of it is AI? Where the AI figures differ from total growth, which better reflects the AI business?
   - How much of the growth is organic, and how much comes from acquisitions or an easy comparison with a weak period?
   - Is gross margin far above its history, suggesting part of the growth comes from higher prices rather than more volume?

3. How much could the company's sales grow over the next one to two years?
   - Where is demand growing in the company's sub-sectors, according to the Upside sections of `AI Sub-Sectors.md`?
   - Do the company's products and customers sit where that demand is growing?
   - How much could that demand add to the company's sales growth, given the size of the company and the share of its sales that comes from each sub-sector?
   - What backlog, remaining performance obligations, multiyear agreements, or new capacity does the company report? How large are they relative to sales, how much will turn into sales within a year, and can customers cancel or delay them?
   - What sales growth does management project, and over what period?

4. What could hold the company's sales growth below its potential over the next one to two years?
   - Which downsides in `AI Sub-Sectors.md` apply to the company's sub-sectors, and how exposed is the company's business to each of them?
   - How would the company's sales fare in the pessimistic scenario in `AI Scenarios.md`?
   - How much of the company's sales depends on a few customers or suppliers, and is any of that demand circular, coming from customers that the company invests in or finances, or that invest in the company?
   - What challenges to the company's growth does management discuss?
   - Could the company's businesses outside AI cushion a slowdown in its AI sales? Are they in markets growing on their own, or exposed to risks of their own, such as an industrial cycle or commodity prices?

### Output

The output file already has a header for each of questions 2 to 4. Write each answer under its header, in order. When you finish, commit the output file and push it to the main branch.

### Considerations
- Read the level of growth and its change together, not mechanically. High growth that is slowing can still be strong growth. Sharp acceleration from a low level can still be modest growth. The strongest picture is high growth that is also speeding up.
- Judge acceleration from the actual sequence of periods, and don’t assume a direction just because growth is fast, or because it’s rising. Growth can accelerate every period while the acceleration itself is shrinking: +5pp, then +19pp, then +7pp is positive (accelerating) each time, but the pace of acceleration peaked in the second period and has since cooled.
- The % change columns in Detailed Financials are sequential (quarter over quarter) or fiscal year over fiscal year. They are not the sales growth figures in the Sales section.
- The segment figures are for the latest fiscal year and can lag the quarterly figures.
- Where fewer than five years are available, the gross margin’s five-year low says how many it covers. The five-year low in gross margin may itself have been an unusual year, abnormally low or high, so check today’s margin against the longer history in the full statements, which go back about ten years.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Taking an acceleration at face value when it comes from an easy comparison. Growth measured against a weak period a year earlier looks faster than the business is.
- Judging the opportunity without regard to the size of the company. The same opportunity adds far more to a small company’s growth than to a large one’s, so weigh it against the company’s sales (TTM Sales). Market cap is useful context alongside it, since it is how investors usually gauge a company’s size, but judge the effect on growth against sales.
- Taking the timelines and growth claims you read at face value. New technology attracts optimism, and companies, news, and analysts tend to run ahead of what has actually been built. Treat them as optimistic until the numbers back them.
- Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information.
- Excluding acquired revenue. An acquired business’s revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.

---

## Financial status

This session answers questions 5 to 7 of a deep dive on {TICKER}: what the company is investing in AI, how healthy its margins are, and whether it can fund its growth and its AI investment from its own cash, including in a downturn. Together they answer one question: is the company’s growth sustainable, given its finances? The answers go in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `{OUTPUT_FILE}` — The answers to questions 1 to 4, on the company’s role in AI and its growth. Build on them instead of restating them.
- `AI Scenarios.md` — Two scenarios for the AI buildout over the next one to two years, base and pessimistic: what each assumes, how each sub-sector is likely to fare in it, and the considerations for judging a company in each. It is context, not data about the company.
- `{TICKER}_ai_extracts.md` — Verbatim passages from the company’s fetched files, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials, peer comparison), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

**Available.** You do not have to read these. Read one, in full through the reader script, only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly: `{TICKER}_inc_a.json`, `{TICKER}_inc_q.json`, `{TICKER}_bal_a.json`, `{TICKER}_bal_q.json`, `{TICKER}_cf_a.json`, `{TICKER}_cf_q.json`.

### Questions

5. What is the company investing in AI, and what is that investment bringing to the business?
   - What is the company building or buying for AI, such as new capacity, facilities, products, or acquisitions?
   - What are the company's AI investments bringing to the business so far, such as capacity coming online, new products, or sales from acquired businesses?
   - How much of the company's spending goes to AI? If the company does not break it out, say so.
   - How has the company's investment changed against its own history, including capital spending (as a share of sales and compared with depreciation) and research and development?

6. How healthy are the company's margins, and what is AI doing to them?
   - What are the company's gross margin and operating margin, and are they high or low for the kind of business it is?
   - How have the company's gross margin and operating margin changed over the last several years, and are they widening or narrowing?
   - Where is the company's gross margin relative to its five-year low? If it is far above, what is driving the gap, and is it likely to last?
   - Is the cost of AI squeezing the company's margins, whether from serving AI (such as inference) or from its AI investments (such as depreciation on new capacity and research and development)?

7. Can the company fund its growth and its AI investment from its own cash, and keep doing so in a downturn?
   - How much cash does the company's business generate, measured as operating cash flow, free cash flow, and free cash flow after stock-based compensation?
   - How dependable is that cash: has free cash flow been consistent over the last five years, and does today's cash flow rest on margins far above history or on customer prepayments?
   - How is the company paying for its AI investment: from its own cash, or with debt or new shares, and how has that changed its debt and share count?
   - Is the company's AI investment earning a return yet, or is the company burning cash?
   - In a downturn such as the pessimistic scenario in `AI Scenarios.md`, could the company carry its debt and keep investing?

### Output

The output file already has a header for each of questions 5 to 7. Write each answer under its header, in order. When you finish, commit the output file and push it to the main branch.

### Considerations

**Cash generation**
- OCF margin is the cash the business generates from operations as a share of sales. It is harder to dress up than earnings: a company can flatter its profits with accounting choices, but not its cash. Negative OCF means the business itself is consuming cash and has to be funded from cash on hand, new debt or new shares.
- FCF margin is what remains after capital spending, so the gap between OCF and FCF is how much the company is reinvesting in equipment, facilities and capacity. Heavy investment funded by strong operating cash is very different from operating cash burn: a company with strong OCF and negative FCF is choosing to invest from a position of strength, while a company with negative OCF has no such choice. Spending on research and development is already taken out of OCF, and acquisitions do not appear in the gap, so a small gap does not mean a company is not investing.
- Capital intensity differs by industry. A manufacturer or infrastructure company has to spend more on equipment to grow than a software company, so a thin FCF margin is not weakness on its own if OCF is healthy.
- CapEx/D&A compares capital spending with depreciation, and is displayed as a percentage (150% means 1.5x). Below 1.0x, the company is spending less than its assets are depreciating: either an asset-light business model or underinvestment that will eventually impair competitiveness. Around 1.0x is maintenance mode, replacing assets roughly as they wear out. Above 1.5x is active growth investment beyond replacement: acceptable, even desirable, if returns on that investment are strong, and concerning if sustained high capital spending isn’t translating into revenue or margin growth. Large acquisitions raise D&A through the amortization of acquired intangibles, which makes the ratio appear artificially low; capital spending as a share of sales is then the cleaner measure.
- A low gross margin reflects the business model, so it is not a reason to mark a company down.
- Financial status is judged on the company’s figures, not its size.

**How real the cash is**
- Stock-based compensation pays employees in shares instead of cash, so it is a real cost that OCF and FCF do not show: it is added back to operating cash flow. SBC as a share of sales is how much of the cash flow depends on paying people in stock. Where it is large compared with FCF, FCF minus SBC is a truer measure of what the business generates for its owners, and it may be small or negative even when FCF looks strong. A company can keep its share count flat by spending cash on buybacks to offset the dilution, in which case the dilution does not show in the share count but the cash is still spent.
- OCF / Net Income compares reported profit with the cash actually collected. Above 1.1 suggests conservative accounting or efficient working capital management; 0.8 to 1.1 is reasonable earnings quality; below 0.8, earnings significantly exceed cash generation, suggesting potential revenue recognition issues, working capital consumption, or reserve inadequacy. A ratio above 1.1 does not automatically indicate conservative accounting: SBC inflates OCF relative to net income but does not improve earnings quality.

**How dependable the cash is**
- The last five fiscal years of FCF margin show whether today’s figure is typical, improving, or an unusual year. Steady positive FCF is the sign of a self-funding business. A single year can be distorted by a one-off, such as a large settlement or a termination fee received, so read the history as a pattern. Fewer than five years usually means a recent listing.
- The gross margin’s Δ vs Trough in Key Metrics shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. Where fewer than five years are available, the figure says how many it covers. If it is far above, part of today’s cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back; what matters then is whether it could still afford its current level of investment. The five-year low may itself have been an unusual year, abnormally low or high, so check today’s margin against the longer history in the full statements, which go back about ten years. A negative figure means margins are below every recent yearly level.
- If deferred revenue on the balance sheet has risen sharply over the year, part of today’s operating cash may be customers paying in advance. For a business that sells equipment or builds projects, these prepayments can reverse as the orders are delivered, so today’s cash flow may overstate what is normal. For a software or subscription business, deferred revenue grows normally as it bills customers in advance, and a rise is not a warning sign. Deferred revenue in the full statements can be missing or wrong, so customer deposits or advance payments in the extracts are worth checking too.

**Funding**
- The Shares Out row shows basic weighted shares. A clear rise over the year while cash flow is weak suggests the company is funding itself by selling shares. A rise while cash flow is strong more likely comes from stock compensation, which the SBC figure shows, or an acquisition paid in stock. A large jump around an IPO in the past year reflects the listing, not ongoing dilution. A fall means buybacks.
- Spending on acquisitions, and whether it was paid for from cash, with new debt, or with new shares, often explains a jump in debt or share count.

**Debt**
- Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question.
- Cash Runway in Key Metrics is how many years cash and short-term investments would cover the current rate of free cash outflow, where FCF is negative; where FCF is positive it shows n/a. A short runway means the company will need to raise money or slow its investment. For a company investing heavily from strong OCF, raising money is usually a choice rather than a strain; for one with negative OCF, it is a dependence. It assumes the last four quarters’ cash outflow continues, which can change quickly in a fast-growing company, and it leaves out credit lines the company has not drawn, so treat it as a rough guide.
- Net debt counts cash and short-term investments together, and the detailed financials show each separately. Short-term investments are usually bonds and bills that can be turned into cash quickly, but they can include stakes in public companies, whose value can swing. Where they are large, look at how much of the cushion is cash and how much is short-term investments.
- Interest coverage is how many times operating profit covers the interest on the debt. The lower it is, the less room the company has if profits fall.
- Total debt includes lease liabilities, so a company with large leases can show debt without having borrowed.
- Amounts from the financial statements are in the company’s reporting currency, shown by its currency code (for example, 39.47B EUR) where it is not US dollars; do not convert them.
- Quarterly Debt/Sales, Debt/OCF, and ROIC are not annualized. Read them from the annual and trailing twelve month columns.
- Debt matters more in a downturn, because the payments continue while revenue falls. Where a few customers account for a large share of sales, losing one would hit cash flow and the ability to carry the debt.

**Return**
- ROIC measures how many cents of after-tax operating profit the business generates for every dollar of debt and equity deployed in it. Above 20% is strong; 10 to 20% is moderate; below 10% is weak, and growth may destroy value. The trend is as informative as the level. Where the company reports no return on its AI investment, ROIC is a rough measure of the return on its spending as a whole. A business can boost ROIC by underinvesting, because fully depreciated assets shrink the capital base, so read it alongside CapEx/D&A.

---

## Valuation

This session answers questions 8 and 9 of a deep dive on {TICKER}: where the company’s valuation and stock price stand now, and whether the price is running ahead of or behind the company’s growth. Together they answer one question: how much of the potential growth is already in the price? The answers go in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `{OUTPUT_FILE}` — The answers to questions 1 to 7, on the company’s role in AI, its growth, and its financial status. Build on them instead of restating them.
- `{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials, peer comparison), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

**Available.** You do not have to read these. Read one, in full through the reader script, only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly: `{TICKER}_inc_a.json`, `{TICKER}_inc_q.json`, `{TICKER}_bal_a.json`, `{TICKER}_bal_q.json`, `{TICKER}_cf_a.json`, `{TICKER}_cf_q.json`.

### Questions

8. Where do the company's valuation and stock price stand now?
   - What is the company's EV/sales, and, where its earnings are meaningful, its P/E?
   - Are those multiples high or low for the kind of business the company is?
   - How far has the stock price moved over the past 24 months, and how far is it from its 52-week high?
   - How does that price move compare with the growth in the company's sales over the same period?
   - What does the news say is behind the price move, and what do analyst ratings say about the company?

9. Is the stock price running ahead of or behind the company's growth?
   - How much of the company's potential growth is already showing in its sales, and how much is still ahead?
   - Do the company's multiples fit the growth still ahead, or do they leave little room if growth falls short?
   - If the company's margins are far from their usual level, based on its own history, what would its multiples be at normal margins?
   - Does the stock's price move reflect a change in mood or a real change in the business?

### Output

The output file already has a header for each of questions 8 and 9. Write each answer under its header, in order. When you finish, commit the output file and push it to the main branch.

### Considerations
- EV/sales and P/E show how much investors pay for each dollar of sales and of earnings. EV/sales leads, because every company has it. P/E is blank when earnings are zero or negative, and can be very high when earnings are thin or a company has only just turned profitable, so use it alongside EV/sales where earnings are meaningful. On their own, the multiples only describe the price. What matters is what that price is buying.
- The data summary shows two P/Es. GAAP P/E is the market cap over the last four quarters’ reported net income, both in US dollars, so acquisition costs or one-off charges can push it up. Adjusted P/E is the price over the last four quarters’ adjusted earnings per share, the figure the company reports against analysts’ estimates, which leaves out items the company chooses to exclude. Either can be the higher.
  - OCF / Net Income in the detailed financials checks the earnings behind GAAP P/E. Below 0.8, earnings run well ahead of cash, so the P/E looks cheaper than the business is; above 1.1, costs that use no cash, such as depreciation, may be holding earnings down, so it looks more expensive.
- Multiples differ by the kind of business, so a multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.
- A high multiple can be justified when exceptional growth is still ahead. When the growth is modest, or is already showing in sales with little more ahead, the same multiple means the price already counts most of that growth. Extreme multiples leave little room for a shortfall, even when growth is strong.
- The multiples are measured at today’s margins, so where margins are far from their usual level, the multiples can mislead: well above it, they look cheaper than they would at normal margins; well below it, more expensive. The gross margin’s Δ vs Trough in Key Metrics shows how far the last four quarters’ gross margin is above its lowest yearly level of the last five years; a negative figure means it is below all of them. Where fewer than five years are available, the figure says how many it covers. The five-year low may itself have been an unusual year, abnormally low or high, so check today’s margin against the longer history in the full statements, which go back about ten years.
- Compare how far the price has moved with the growth over the same period, to judge whether the move reflects mood or a real change in the business. The news and analyst ratings give the market’s explanation for a move, not necessarily its cause.
  - A large fall with growth still intact and pessimistic sentiment may mean the price has fallen behind the business.
  - A large fall with weakening growth may be justified.
  - A large rise with optimistic sentiment may mean much is already priced in.
- The news may predate the prices in the data summary. Where they differ, use the data summary’s figures for anything priced, and the news for context and reasons.
- Multiples worked out from the figures, such as EV/sales on annualized latest-quarter revenue, are fine alongside the given figures if you say how you got them. They do not replace the given figures.

---

## Wrap-up

This session answers questions 10 to 13 of a deep dive on {TICKER}: how credible management's account of the AI opportunity is, how big the gap is between what the price already pays for and the company's growth and financial strength, how the market's view compares with this analysis, and how certain the analysis is. It finishes this analysis first, with management's credibility and the gap, so that outside opinion does not steer the verdict. Only then does it compare the verdict with the market's view and set out what would make the analysis clearer. Last, it writes the Summary. The answers go in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `{OUTPUT_FILE}` — The answers to questions 1 to 9, on the company's role in AI, its growth, its financial status, and its valuation. Build on them instead of restating them.
- `{TRANSCRIPT_1}` and `{TRANSCRIPT_2}` — The full transcripts of the company's two most recent earnings calls: management's prepared remarks, and the analysts' questions with management's answers.

**Available.** You do not have to read these. Read one, in full through the reader script, only when a figure needs verifying or the required context is incomplete:
- `{TICKER}_ai_extracts.md` — Verbatim passages from the company's fetched files, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `{TICKER}_data_summary.md` — The company's fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials, peer comparison), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.
- The full financial statements, annual and quarterly: `{TICKER}_inc_a.json`, `{TICKER}_inc_q.json`, `{TICKER}_bal_a.json`, `{TICKER}_bal_q.json`, `{TICKER}_cf_a.json`, `{TICKER}_cf_q.json`.

### Questions

10. How credible is management's account of the company's AI opportunity?
    - How transparent is management about AI: does it give figures and specifics, and answer analysts' questions directly, or speak in general terms and deflect?
    - Has management's account of the AI opportunity stayed consistent between the two most recent earnings calls, or have its guidance, emphasis, or confidence shifted?
    - Do management's statements about AI match the company's actions, in what the company is spending on AI and what that spending is returning?

11. How big is the gap between what the price already pays for and the company's growth and financial strength?
    - What sales growth and margins does the current price imply over the next one to two years?
    - What sales growth and margins does the analysis support, given the company's potential growth, the risks to that growth, and its ability to fund the growth from its own cash?
    - How big is the gap between what the price implies and what the analysis supports (none, small, moderate, or large), and is the price ahead of or behind the company?
    - How confident is that read, given how solid the evidence behind it is?

12. How does the market's view of the company compare with this analysis?
    - What are analysts most concerned about on the earnings calls?
    - What are analysts most excited about on the earnings calls?
    - Do those concerns and hopes match the risks and growth this analysis found, or do analysts see something this analysis missed, or miss something it found?

13. How certain is this analysis, and what would make it clearer?
    - What are the key facts and assumptions this analysis rests on?
    - How certain is each key fact and assumption, given the evidence behind it?
    - Which key facts and assumptions are still unclear, and which of those unclear items could a targeted search of the company's filings and transcripts, or a web search, resolve now, and how: which file or terms to search, or which document to find?
    - Beyond the regular earnings releases, what specific future figure, disclosure, or event would clarify the unclear items that research cannot resolve now, or move the price toward the company's growth?

### Output

The output file already has a header for each of questions 10 to 13, and a Summary header at the top. Write each answer under its header, in order.

Then write the Summary under its header, for a reader who may read only that part. Give each of these six parts a `###` header, and keep each to one or two paragraphs at most. Draw only from the answers, and introduce no new figures or claims.
- **Overall.** The verdict: how big the gap is between the price and the company, from question 11.
- **AI role.** From question 1.
- **Growth.** From questions 2 to 4.
- **Financial status.** From questions 5 to 7.
- **Valuation.** From questions 8 and 9.
- **Unresolved items.** From question 13.

When you finish, commit the output file and push it to the main branch.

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
