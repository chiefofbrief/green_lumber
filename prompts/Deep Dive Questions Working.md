# Deep Dive Questions — Working Document

Working file for rebuilding the question list in `prompts/AI Stock Analysis Prompt.md`. The existing list is copied exactly from the original prompt. The new list is written from scratch, then the two are compared.

## Existing questions (copied exactly from the original prompt)

1. What does the company do, how central is AI to it, and where does it sit in the AI stack?
   - What does it make or sell, and who buys it?
   - How much of the business is AI, as far as the segments, news, or company disclosures show, and is AI the core of the product and growth or an add-on? If not disclosed, say so.
   - Given that, where does it sit in the AI stack? For example, is it a physical bottleneck, agentic infrastructure, existing software, or physical AI? If it fits none of these, say so.

2. How fast are sales growing, and is the pace speeding up or slowing down?
   - What is the annual growth rate? Is it accelerating or decelerating?
   - What is the quarterly growth rate? Is it accelerating or decelerating? Does it agree with the annual picture?
   - Which segments are driving the growth?

3. Which infrastructure constraint does it address, and how durable is that constraint over the next one to two years?
   - Which constraint does it address (for example, memory, networking, power, or the controls agents need to be trusted)? If none, say so.
   - Which levers are working against that constraint (getting more of it, using less of it, or using something else), and how many are there?
   - Given those levers, how durable is the constraint over the next one to two years?

4. Are margins worthwhile, and what is AI doing to them?
   - Is gross margin worthwhile, and where does it sit against its own history and trough?
   - Is operating margin moving the same way, and is it widening or narrowing?
   - Are current margins unusually high or low for this company, and is AI part of the reason?

5. Is the business generating real cash?
   - How much operating cash flow is the company generating, and how does that compare with its own history?
   - How much of that operating cash flow is left as free cash flow after capital spending, and how does free cash flow compare with its own history and trough?
   - Does the cash flow look strong enough to be real, or is something such as stock-based compensation or acquisition-related charges inflating it?

6. What investments is the company making in AI, and how much do they cost?
   - What is the company building or buying for AI (for example, plants, capacity, infrastructure, acquisitions, or new products)?
   - Does the company disclose how much it is spending on AI? If not, say so.
   - How has the company’s spending changed against its own history, especially in the areas an AI push would most likely show up in, such as capex and R&D?

7. How is the company paying for its AI investments?
   - Does the company’s free cash flow cover its AI investments?
   - Where it doesn’t, what else is covering the shortfall (for example, cash on hand or debt)?
   - How does that choice affect the company’s total debt, its interest coverage, and the dilution of existing shareholders?

8. What return is the company earning on its AI investments?
   - What return, or growth, does the company attribute to its AI investments? If none is disclosed, say so.
   - If none is disclosed, what does ROIC suggest about the return on the company’s spending as a rough proxy, and is it rising or falling?
   - Is the return so far large enough to justify what the company has spent on AI and how it has paid for it?

9. What is management saying about the AI opportunity, and how realistic does it sound?
   - How committed is management to the AI opportunity, as shown by what it says about its plans and priorities?
   - Does management’s language match its actions on spending and investment, or does it say more than it does?
   - How openly does management discuss the challenges and risks to the AI opportunity, or does it focus only on the upside?

10. What are the risks to its growth?
    - What does the company’s growth depend on (for example, data center construction, hyperscaler budgets, or agent adoption)?
    - How exposed is that to a small number of customers, suppliers, or sources of demand (for example, a few hyperscalers)?
    - What could cause that demand or supply to weaken or be replaced, according to the framework’s risks (for example, circular demand, more expensive funding, or a bigger layer absorbing what it sells)?

11. How much of the growth opportunity is still ahead over the next one to two years?
    - What growth is still ahead over the next one to two years (for example, guidance, customer commitments, or capacity coming online)?
    - How much of the growth has already shown up in sales, and is the pace holding?
    - Based on both, how much runway is left compared with what has already happened?

12. Is the price running ahead of or behind sales growth?
    - How far has the stock price moved over the past 24 months, and how does that compare with the growth in sales over the same period?
    - Is the company growing fast enough to justify its EV/Sales and P/E, and how do those compare with the peer’s?
    - For the current price to hold over the next one to two years, what would sales growth and margins need to look like, and is that realistic given the company’s growth trend, constraint, and margins?

13. Could it withstand a downturn?
    - What could a downturn look like for it (for example, sales falling, margins compressing, hyperscaler spending slowing, or a major customer cancelling orders)?
    - What would that do to the company’s cash flow, debt, and interest coverage?
    - Could the company keep investing through it?

14. Which investment implications does it line up with?
    - Which of the framework’s investment implications fit it best, and why?
    - If none fit, what does that say about it?

## What the deep dive must answer

Everything revolves around growth. Financial status is whether the growth is sustainable; valuation is how much of it the price already reflects.

- **AI role** — the baseline for growth: what the company makes or sells and to whom, which sub-sectors it belongs to and what it does in each, how significant a player it is there, and how much of the business is AI and whether AI is core.
- **Growth** — current growth and the segments driving it; potential growth over the next one to two years (where its sub-sectors' upside is, whether the company sits there, its size relative to the opportunity, and how much is already visible versus still ahead); what management says about the AI opportunity and how realistic it sounds; how durable the constraint or need it addresses is; and the risks to the growth. Do not assume the upside in the digital sub-sectors comes later than in the physical ones.
- **Financial status** — whether the growth is sustainable: margins and what AI is doing to them; whether it funds its growth from its own cash, and how real that cash is; what it is investing in AI and what that costs; how it pays for it; whether it can service its debt; whether it is earning a return on the investment or just burning cash; and whether it could hold up in a downturn.
- **Valuation** — how much of the growth and strength the price already reflects: whether the price is running ahead of or behind sales growth, EV/sales, P/E, price history, sentiment, and what the price implies at normal margins.
- **Verdict** — how big the gap is between the price and the company's growth and strength, and what it hinges on.

## Drafting rules

- Each question gets at most five sub-questions.
- Each sub-question asks one thing and names its subject in full, so it makes sense read on its own. No shorthand and no pronouns that point back to an earlier bullet ("capture it", "that growth", "what does management project").
- Before drafting a section, check every source for it (the refresh prompts, `AI Sub-Sectors.md`, `AI Scenarios.md`, the prioritization prompt, the existing question), then keep only what serves the question's purpose.
- Do not restate guidance that already lives in the context files; name the file and the section instead.
- Upside and downside stay apart: nothing about risk goes in the upside questions.
- Build each question from the simplest facts up: the level first, then the trend, then the level against its own history, then the cause. Do not skip the baseline because the sources only discuss how to interpret it.
- Sub-questions are questions, not instructions. Do not paste guidance or file pointers into them.
- No question refers to peers.

## Carried forward

- If the user says they own the stock, how the prompt takes that in at the start: the final sweep.
- A follow-up step in the Flow that chases the unresolved items from question 12 in the sources or by web search: the final sweep.
- "Count each concern once" and "flag a single unverified news item that decides the case": the rules, in the final sweep.
- The five-year low may have been an unusually weak year, so a large gap is a sign, not proof: "Reading the numbers", in the final sweep.
- "Do not assume the upside in the digital sub-sectors comes later than in the physical ones": a common-mistakes list at the end.
- The deep dive may estimate growth, tagged [ESTIMATED] with the math shown, under its existing rules.

## New questions (written from scratch)

### AI role

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors?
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

11. How big is the gap between what the price already pays for and the company's growth and financial strength?
    - What sales growth and margins does the current price imply over the next one to two years?
    - What sales growth and margins does the analysis support, given the company's potential growth, the risks to that growth, and its ability to fund the growth from its own cash?
    - How big is the gap between what the price implies and what the analysis supports (none, small, moderate, or large), and is the price ahead of or behind the company?
    - How confident is that read, given how solid the evidence behind it is?

### Follow-up

12. How certain is this analysis, and what would make it clearer?
    - What are the key facts and assumptions this analysis rests on?
    - How certain is each key fact and assumption, given the evidence behind it?
    - Which key facts and assumptions are still unclear, and which of those unclear items could a targeted search of the company's filings and transcripts, or a web search, resolve now?
    - Beyond the regular earnings releases, what specific future figure, disclosure, or event would clarify the unclear items that research cannot resolve now, or move the price toward the company's growth?
