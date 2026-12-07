# AI Deep Dive

An in-depth analysis of one company's stock: whether it can deliver a return over the next one to two years through its position in AI.

## Files
- `AI Deep Dive Shared Instructions.md`: what every session reads first: its role, the rules, how the answers are written, and the reader script
- `Deep Dive Prompts.md`: the five session prompts, in the order they run
- `AI Data Fetch Prompt.md`: fetches the company's data by running `profile.py`, `numbers.py`, `analyst.py`, `news.py`, `management.py`, `earnings_calls.py` and `sec_filings.py`, then combines their reports into the data summary
- `AI Data Extraction Prompt.md`: builds the company's AI extracts from its 10-K, 10-Q, earnings calls, news and profile, with three scripts written into the prompt: one that runs the searches and stages the passages, a reader script, and one that applies the removals
- `scripts/deep_dive_setup.py`: creates the output file with every header

## Sessions

Each session reads the shared instructions first, then its own context: required files in full, and available files only when a figure needs verifying or the required context is incomplete. It answers its questions, then commits and pushes. The questions below are the same, word for word, as in each session's prompt.

### AI role

- Required: `AI Sub-Sectors.md`, the extracts, the data summary

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors, and what gives it an edge there that would be hard to copy, such as low costs, scarce IP, real distribution, or a strong brand?
   - How much of the business is AI, and is AI core to its products and growth or an add-on? If not disclosed, say so.
   - What are its businesses outside AI, how large are they, and what drives their demand?

### Growth

- Required: the answer to question 1, `AI Sub-Sectors.md`, the extracts, the data summary; `AI Scenarios.md`, read only after questions 2 and 3 are written
- Available: the full financial statements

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

### Financial status

- Required: the answers to questions 1 to 4, `AI Scenarios.md`, the extracts, the data summary
- Available: the full financial statements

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

- Required: the answers to questions 1 to 7, the data summary
- Available: the full financial statements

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

- Required: the answers to questions 1 to 9, the two most recent earnings call transcripts
- Available: the extracts, the data summary, the full financial statements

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
    - Which key facts and assumptions are still unclear, and which of those unclear items could a targeted search of the company's filings and transcripts, or a web search, resolve now?
    - Beyond the regular earnings releases, what specific future figure, disclosure, or event would clarify the unclear items that research cannot resolve now, or move the price toward the company's growth?
