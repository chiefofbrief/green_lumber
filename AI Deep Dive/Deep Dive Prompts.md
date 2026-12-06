# AI Deep Dive Prompts

The prompts for a deep dive, one per session, in the order they run. `README.md` says how to run them. Every session reads `AI Deep Dive/AI Deep Dive Shared Instructions.md` in full before its prompt.

---

## AI role

This session answers question 1 of a deep dive on {TICKER}: what the company does and its role in AI. The answer goes in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive/AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `AI Sub-Sectors.md` — The AI sub-sectors: what each covers and the kinds of companies in it, where its growth is, and what could hold it back. Use it to place the company in its sub-sectors. It is context, not data about the company.
- `data/companies/{TICKER}/{TICKER}_ai_extracts.md` — Verbatim passages from the company’s 10-K, 10-Q, earnings calls, news, and profile, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `data/companies/{TICKER}/{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

### Question

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors, and what gives it an edge there that would be hard to copy, such as low costs, scarce IP, real distribution, or a strong brand?
   - How much of the business is AI, and is AI core to its products and growth or an add-on? If not disclosed, say so.
   - What are its businesses outside AI, how large are they, and what drives their demand?

### Output

The output file already has a header for question 1. Write the answer under it. When you finish, commit and push the output file.

### Common mistakes to avoid
- Treating thin coverage as evidence against. For a lower-profile company, no AI story in the news is missing information.
- Taking the segment table in the data summary as complete when it is marked incomplete. Take the full segment breakdown from the 10-K and 10-Q passages in the extracts.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.

---

## Growth

This session answers questions 2 to 4 of a deep dive on {TICKER}: how fast sales are growing now, how much they could grow over the next one to two years, and what could hold that growth back. The answers go in the output file, `{OUTPUT_FILE}`.

### Context

Read `AI Deep Dive/AI Deep Dive Shared Instructions.md` in full first. It holds the instructions for every session, including the reader script.

**Required.** Then read each of these in full, through the reader script:
- `{OUTPUT_FILE}` — The answer to question 1, on what the company does and its role in AI. Build on it instead of restating it.
- `AI Sub-Sectors.md` — The AI sub-sectors: what each covers and the kinds of companies in it, where its growth is (Upside), and what could hold it back (How the downsides apply, and any downside specific to it). It is context, not data about the company.
- `data/companies/{TICKER}/{TICKER}_ai_extracts.md` — Verbatim passages from the company’s 10-K, 10-Q, earnings calls, news, and profile, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `data/companies/{TICKER}/{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

Read this one only after the answers to questions 2 and 3 are written, before you start question 4, so the pessimistic scenario does not color the upside:
- `AI Scenarios.md` — Two scenarios for the AI buildout over the next one to two years, base and pessimistic: what each assumes, how each sub-sector is likely to fare in it, and the considerations for judging a company in each. It is context, not data about the company.

**Available.** You do not have to read these. Read one, in full through the reader script, only when a figure needs verifying or the required context is incomplete:
- The full financial statements, annual and quarterly, in `data/companies/{TICKER}/raw/`: `{TICKER}_inc_a.json`, `{TICKER}_inc_q.json`, `{TICKER}_bal_a.json`, `{TICKER}_bal_q.json`, `{TICKER}_cf_a.json`, `{TICKER}_cf_q.json`.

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

The output file already has a header for each of questions 2 to 4. Write each answer under its header, in order. When you finish, commit and push the output file.

### Reading the numbers
- Read the level of growth and its change together, not mechanically. High growth that is slowing can still be strong growth. Sharp acceleration from a low level can still be modest growth. The strongest picture is high growth that is also speeding up.
- Judge acceleration from the actual sequence of periods, and don’t assume a direction just because growth is fast, or because it’s rising. Growth can accelerate every period while the acceleration itself is shrinking: +5pp, then +19pp, then +7pp is positive (accelerating) each time, but the pace of acceleration peaked in the second period and has since cooled.
- The % change columns in Detailed Financials are sequential (quarter over quarter) or fiscal year over fiscal year. They are not the sales growth figures in the Sales section.
- The segment figures are for the latest fiscal year and can lag the quarterly figures.
- The five-year low in gross margin can be an unusually weak year, so treat a large gap above it as a possible sign, not proof.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Taking an acceleration at face value when it comes from an easy comparison. Growth measured against a weak period a year earlier looks faster than the business is.
- Judging the opportunity without regard to the size of the company. The same opportunity adds far more to a small company’s growth than to a large one’s, so weigh it against the company’s sales (TTM Sales). Market cap is useful context alongside it, since it is how investors usually gauge a company’s size, but judge the effect on growth against sales.
- Taking the timelines and growth claims you read at face value. New technology attracts optimism, and companies, news, and analysts tend to run ahead of what has actually been built. Treat them as optimistic until the numbers back them.
- Treating thin coverage as evidence against. For a lower-profile company, no AI story in the news is missing information.
- Excluding acquired revenue. An acquired business’s revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.
