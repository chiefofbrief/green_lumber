# Deep Dive Questions

The final question list for the deep dive, written from scratch to replace the 14 questions in `prompts/AI Stock Analysis Prompt.md`.

## What the deep dive must answer

Everything revolves around growth. Financial status is whether the growth is sustainable; valuation is how much of it the price already reflects.

- **AI role** — the baseline for growth: what the company makes or sells and to whom, which sub-sectors it belongs to and what it does in each, how significant a player it is there, and how much of the business is AI and whether AI is core.
- **Growth** — current growth and the segments driving it; potential growth over the next one to two years (where its sub-sectors' upside is, whether the company sits there, its size relative to the opportunity, and how much is already visible versus still ahead); what management says about the AI opportunity and how realistic it sounds; and the risks to the growth. Do not assume the upside in the digital sub-sectors comes later than in the physical ones.
- **Financial status** — whether the growth is sustainable: margins and what AI is doing to them; whether it funds its growth from its own cash, and how real that cash is; what it is investing in AI and what that costs; how it pays for it; whether it can service its debt; whether it is earning a return on the investment or just burning cash; and whether it could hold up in a downturn.
- **Valuation** — how much of the growth and strength the price already reflects: whether the price is running ahead of or behind sales growth, EV/sales, P/E, price history, sentiment, and what the price implies at normal margins.
- **Verdict** — how big the gap is between the price and the company's growth and strength, and what it hinges on.

## Context

Required context is set by section; where a file is needed only at one question, the section says so. Files listed as available are not required, and the agent may read them when it needs to verify something or the required context is incomplete. The agent reads each required file in full, and reads only its required context: no searches while answering. Where the required context leaves a gap, the agent flags it. Question 13 collects the gaps, and a follow-up step at the end runs targeted searches for those items only, with a cap.

- **AI role (question 1):** `AI Sub-Sectors.md`, `{TICKER}_ai_extracts.md`, `{TICKER}_data_summary.md`.
- **Growth (questions 2–4):** `AI Sub-Sectors.md`, `{TICKER}_ai_extracts.md`, `{TICKER}_data_summary.md`. `AI Scenarios.md` is read only on reaching question 4, after questions 2 and 3 are written, so the pessimistic scenario does not color the upside.
- **Financial status (questions 5–7):** `AI Scenarios.md`, `{TICKER}_ai_extracts.md`, `{TICKER}_data_summary.md`. Not required, but available whenever a figure needs verifying or the data summary is incomplete: the full financial statements, annual and quarterly, in `data/companies/{TICKER}/raw/` (`{TICKER}_inc_a.json`, `_inc_q`, `_bal_a`, `_bal_q`, `_cf_a`, `_cf_q`).
- **Valuation (questions 8–9):** `{TICKER}_data_summary.md`. The full financial statements are available as in financial status. Not `AI Scenarios.md`: the downside is already in the earlier answers, and the pessimistic scenario can anchor the model toward fear where it is not needed.
- **Wrap-up and follow-up (questions 10–13):** the earnings call transcripts, `{TICKER}_earnings_*.md`, read in full. Available: `{TICKER}_data_summary.md`, `{TICKER}_ai_extracts.md`, and the full financial statements. Questions 12 and 13 rest on the earlier answers.

Every section after the first also reads the answers already written in the output file before it starts.

## Questions

### AI role

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors, and what gives it an edge there that would be hard to copy, such as low costs, scarce IP, real distribution, or a strong brand?
   - How much of the business is AI, and is AI core to its products and growth or an add-on? If not disclosed, say so.
   - What are its businesses outside AI, how large are they, and what drives their demand?

### Growth: upside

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

### Growth: downside

4. What could hold the company's sales growth below its potential over the next one to two years?
   - Which downsides in `AI Sub-Sectors.md` apply to the company's sub-sectors, and how exposed is the company's business to each of them?
   - How would the company's sales fare in the pessimistic scenario in `AI Scenarios.md`?
   - How much of the company's sales depends on a few customers or suppliers, and is any of that demand circular, coming from customers that the company invests in or finances, or that invest in the company?
   - What challenges to the company's growth does management discuss?
   - Could the company's businesses outside AI cushion a slowdown in its AI sales? Are they in markets growing on their own, or exposed to risks of their own, such as an industrial cycle or commodity prices?

### Financial status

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

### Valuation

8. Where do the company's valuation and stock price stand now?
   - What is the company's EV/sales, and, where its earnings are meaningful, its P/E?
   - Are those multiples high or low for the kind of business the company is?
   - How far has the stock price moved over the past 24 months, and how far is it from its 52-week high?
   - How does that price move compare with the growth in the company's sales over the same period?
   - What does the news say is behind the price move, and what do analyst ratings say about the company?

9. Is the stock price running ahead of or behind the company's growth?
   - How much of the company's potential growth is already showing in its sales, and how much is still ahead?
   - Do the company's multiples fit the growth still ahead, or do they leave little room if growth falls short?
   - If the company's margins are far above its own history, what would its multiples be if margins fell back to normal?
   - Does the stock's price move reflect a change in mood or a real change in the business?

### Wrap-up

10. How credible is management's account of the company's AI opportunity?
    - How transparent is management about AI: does it give figures and specifics, and answer analysts' questions directly, or speak in general terms and deflect?
    - Has management's account of the AI opportunity stayed consistent between the two most recent earnings calls, or have its guidance, emphasis, or confidence shifted?
    - Do management's statements about AI match the company's actions, in what the company is spending on AI and what that spending is returning?

11. How does the market's view of the company compare with this analysis?
    - What are analysts most concerned about on the earnings calls?
    - What are analysts most excited about on the earnings calls?
    - Do those concerns and hopes match the risks and growth this analysis found, or do analysts see something this analysis missed, or miss something it found?

12. How big is the gap between what the price already pays for and the company's growth and financial strength?
    - What sales growth and margins does the current price imply over the next one to two years?
    - What sales growth and margins does the analysis support, given the company's potential growth, the risks to that growth, and its ability to fund the growth from its own cash?
    - How big is the gap between what the price implies and what the analysis supports (none, small, moderate, or large), and is the price ahead of or behind the company?
    - How confident is that read, given how solid the evidence behind it is?

### Follow-up

13. How certain is this analysis, and what would make it clearer?
    - What are the key facts and assumptions this analysis rests on?
    - How certain is each key fact and assumption, given the evidence behind it?
    - Which key facts and assumptions are still unclear, and which of those unclear items could a targeted search of the company's filings and transcripts, or a web search, resolve now?
    - Beyond the regular earnings releases, what specific future figure, disclosure, or event would clarify the unclear items that research cannot resolve now, or move the price toward the company's growth?

## Open items

Set aside while drafting `AI Deep Dive/`, to come back to once the other pieces are final.

- **Optimism rule.** "New technology attracts optimism, and companies, news, and analysts tend to run ahead of what has actually been built. Treat the timelines and growth claims you read as optimistic until the numbers back them." Address in the growth and wrap-up prompts.
- **Strength rule.** "In a fast-growing sub-sector, nearly every company can look good for a while, so growth alone does not make one worth owning. The hedge against the tide going out is strength: low costs, healthy financials, strong brands, real distribution, scarce IP. Prefer the company that would still stand if growth slowed, and ask whether it is strong or only riding the tide." Address in the relevant prompts, without making the analysis over-index on it.
- **Searches beyond the required context (grep).** None while answering for now; the Next steps plan handles gaps.
- **Extraction prompt greps.** Could be revised from the sub-sectors vocabulary or the new questions.
- **Financial Metric Interpretation Guide.** Address in the financial status prompt.
- **Summary.** Keep it: a short summary at the top of the output, written last by the wrap-up session, drawing only from the answers. Settle the details in the wrap-up prompt.
- **Items for the section prompts.** Collected while drafting the shared instructions, to consider when each prompt is drafted:
  - Growth: judge acceleration from the actual sequence of periods; the % change columns are sequential; judge a slowdown by its level; acquired revenue counts; don't assume digital upside comes later; the optimism rule.
  - Financial status: CapEx/D&A is shown as a percentage; quarterly debt and ROIC are not annualized; total debt includes leases; a low gross margin is the business model; don't judge on size; the Financial Metric Interpretation Guide.
  - Valuation: judge multiples by the kind of business; the news may predate the prices; multiples worked out from the inputs are fine if shown.
  - Wrap-up: keep the weighing neutral on company size, neither favoring large companies as safer in a downturn (the anchoring `AI Scenarios.md` caused) nor small ones for their upside; weigh it together with the strength rule; count each concern once; flag a single unverified news item that decides the case; concentration and stock pay are not disqualifiers on their own; the strength rule.
  - Every prompt: commit and push when finished; a short self-check.
- **README.** Holds the full process for the user to read, and all the questions, grouped by the session they belong to (they are also in each session prompt). Pointing a session at it to run a deep dive makes that the main session: it checks the data, runs a setup script that creates the output file with every header, commits, and gives each prompt to paste.
- **Section name for common mistakes.** "Common mistakes to avoid" for now. Revisit once all prompts are drafted: if some prompts need positive guidance too, "Guidance" may fit better.
- **Session prompt frame.** Every session prompt follows the same sections: the opening (what the session answers, and where the answers go), Context (the shared instructions first, then Required, then Available), Question(s), Output (write under the headers, then commit and push), Considerations where the prompt needs them, and Common mistakes to avoid where it needs them. Considerations explain how to read something; mistakes correct a bias the model has.
- **Reflexivity.** Whether the stock price or the press coverage is affecting the company's decisions, or its ability to raise money through debt or new shares. Not a sub-question, since it only matters for some companies: it goes in the wrap-up prompt's considerations. Source: `prompts/Stock Data Analysis Prompt.md`, Pass 3.
