# AI Watchlist Refresh Prompts

The prompts for refreshing a company's reads, in the order they run; `AI Watchlist README.md` says which prompts to run for each kind of refresh. Every read is written into the company's row in that read's table in `AI Watchlist/scratch/`, with paragraphs separated by `<br><br>`; never edit `Full Profiles.md` directly.

---

## News

For each row in `AI Watchlist/scratch/News.md`, read the company's news file, `AI Watchlist/scratch/{SYMBOL}_news.md`, in full, and write two reads into its row:
- **News AI:** what the company is actually doing in AI and what it is known for in AI, according to the news: products, customers, deals, AI-related revenue or demand. If there are no AI stories or headlines, say so plainly.
- **News Sentiment:** what people are saying about the company: the tone (excited, worried, mixed, indifferent) and why.

For each read:
- **News AI** (three to five sentences): how the news describes the company's role in AI, if it does; then the AI-related figures, deals, customers, products and guidance it reports; then how the coverage frames the company overall, or that the news says little or nothing about AI.
- **News Sentiment** (three to five sentences): the tone of the coverage; then the stock moves, analyst actions and bull or bear arguments it reports; then any caveats it raises.

### Rules
- Describe only what the news says, and attribute it ("Q3 coverage reported...", "William Blair said...", "headlines frame it as..."). Do not state facts about the company in your own voice, and do not add inferences or conclusions the news does not make.
- Cite concrete evidence from the file: figures, named products or customers, dates.
- Flag thin coverage (few articles). Thin coverage is missing information, not evidence against the company.
- Write in complete sentences.
- Do not judge whether the company belongs on the watchlist.
- Do not use the `|` character in a cell.

---

## AI Role

Before the first company of a session, read `AI Sub-Sectors.md` (repository root) in full. It describes the twelve sub-sectors and the kinds of companies in each.

For each row in `AI Watchlist/scratch/AI Role.md`, read its Current sub-sectors, Description, Revenue by segment and News AI, and the company's filing passages (`AI Watchlist/scratch/{SYMBOL}_filings.md`), then write into its row:
- **Sub-sectors:** the sub-sectors from `AI Sub-Sectors.md` the company belongs to, as a plain comma-separated list using these names: networking, power, electrical, wafers, cooling, data, trust, runtime, processors, racks, memory, tools. Start from the current sub-sectors, then add, drop or keep each based on what the company sells, as the description, the filing passages and the news show it, not on how often it mentions AI. No tiers. If none fit, write "none".
- **AI Role:** a short paragraph or two, about 150-250 words, on what the company does in AI: its products or services and its customers, citing the evidence (figures, named products, customers, dates) and whether it comes from the description, the news, the 10-K or the 10-Q. Where the inputs show how much of the business this is (for example, segment revenue or growth) or how significant a player it is (for example, named customers, customer concentration, partners or market share), include it. Where the inputs show businesses outside AI, say what they are and how large they are. Where News AI or the filing passages report management's guidance, say what it is and over what period. Do not comment on what the inputs leave out.

### Common mistakes to avoid
- Taking Revenue by segment as the whole business when it is marked incomplete. The note says what share of total revenue the listed segments cover; say so, and do not treat the missing part as zero.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Where the inputs are thin or conflict, say so.
- Write in complete sentences.
- Do not assess growth, valuation or whether the company belongs on the watchlist.
- Do not use the `|` character in a cell.

---

## Current growth

**Current growth** is how fast sales are growing now, and whether the pace is speeding up or slowing down. It is the starting point and an indicator of what comes next, but a company growing fast now may not keep doing it.

Two figures give the level of growth:
- **Sales growth TTM:** sales over the last four reported quarters compared with the four quarters before, as a percentage.
- **Sales growth latest Q (YoY):** the latest quarter's sales compared with the same quarter a year earlier.

Two figures give the change in growth:
- **TTM growth accel:** TTM growth now minus TTM growth a year ago, in percentage points. Positive means speeding up.
- **4Q growth accel:** the latest quarter's year-over-year growth minus the same figure four quarters earlier, in percentage points. Positive means speeding up.

Read the level and the change together, not mechanically. High growth that is slowing can still be strong growth. Sharp acceleration from a low level can still be modest growth. The strongest picture is high growth that is also speeding up.

A fifth figure speaks to where the growth is coming from:
- **Gross margin vs 5-yr low:** how far gross margin, what the company keeps from each sale after the direct cost of making it, is above its lowest annual level of the last five years, in percentage points. Where fewer than five years are available, the figure says how many it covers. The current gross margin is the last four quarters (TTM); a negative figure means it is below every yearly level of the last five years. A gap far above history may mean part of the growth is coming from higher prices rather than more volume, and that it may be temporary if prices fall back. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, show how today's margin compares with a longer history and whether the five-year low was unusually low or high.

Where revenue by segment is given, say which segments are driving the growth, noting that these figures are for the latest fiscal year and can lag the quarterly figures.

Where the full statements show that part of the growth comes from an acquisition, or from an easy comparison with a weak period a year earlier, say so.

### Inputs
- The company's row in `AI Watchlist/scratch/Current growth.md`: Sales growth TTM, Sales growth latest Q (YoY), TTM growth accel, 4Q growth accel, Gross margin vs 5-yr low, Revenue by segment.
- `AI Watchlist/scratch/{SYMBOL}_statements.json`: the full statements. Read them when a figure needs explaining.

### Output
Write **Current growth** into the company's row in `AI Watchlist/scratch/Current growth.md`: a short paragraph, about 150-250 words, on the level of growth and its change, read together, stating each figure, and on what the gross margin gap may say about where the growth is coming from.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Interpreting what the figures show together is wanted, such as whether a speed-up is recent; one quarter is a signal, not a trend. Inferences are fine if they are reasonable, supported by the figures and worded as inferences.
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
- A dash means the figure is not available, not zero. Say so where it matters.
- Write in complete sentences.
- Do not compare the company with others, and do not assess potential growth, valuation, financial status or whether the company belongs on the watchlist.
- Do not use the `|` character in a cell.

---

## Potential growth

**Potential growth** is the growth expected over the next 1 to 2 years. It rests on four things, read together:
- **Where the growth is in the company's sub-sectors.** Take this from the Upside subsection of each of its sub-sectors in `AI Sub-Sectors.md`, with the description above it as context.
- **The company's position.** From AI Role: what the company does in AI, whether that sits where the Upside says demand is growing, and how much of its business it is. The growth in a sub-sector does not reach every company in it evenly, and the more of the business it is, the more of the company's own growth depends on it. Where the filing passages show that a few customers account for a large share of sales, say how much of the growth depends on them.
- **Its size relative to the opportunity.** The same opportunity adds far more to a small company's growth than to a large one's, so weigh it against the company's sales (Sales TTM). Market cap is useful context alongside it, since it is how investors usually gauge a company's size, but judge the effect on growth against sales.
- **Its current growth.** From the Current growth read: whether the company is already capturing the upside. Strong current growth in a well-placed company suggests it is. Weak current growth may mean it isn't, or that the upside hasn't arrived yet. If the read notes margins far above history, part of the growth may be temporary.

The read should say how much of the potential growth is already visible in current growth and how much is still ahead. Where the filing passages give backlog, remaining performance obligations, multiyear agreements or new capacity, use them for this: say how much it is relative to sales and, where stated, how much converts within a year and whether it can be cancelled or delayed. Where AI Role or the filing passages report management's guidance, say what it is and over what period.

### Inputs
- `AI Sub-Sectors.md` (repository root): read in full before the first company of a session.
- The company's row in `AI Watchlist/scratch/Potential growth.md`: Sub-sectors, AI Role, Current growth, Sales TTM, Market cap.
- `AI Watchlist/scratch/{SYMBOL}_filings.md`: filing passages.

### Output
Write **Potential growth** into the company's row in `AI Watchlist/scratch/Potential growth.md`: a paragraph or two, usually about 200-300 words (longer if the company genuinely needs it), weighing the four things above, ending with how much of the potential growth is already visible in current growth and how much is still ahead.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. The news covers three months, and covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information.
- Excluding acquired revenue. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Inferences are fine if they are reasonable, supported by the inputs and worded as inferences.
- Leave out the sub-sectors' downsides, meaning the risks listed under each sub-sector's "How the downsides apply". Points about the quality of the growth figures, such as acquisitions or an easy comparison with a weak period, belong in the read.
- When an AI Role figure differs from the company's total growth figures, explain the difference and say which better reflects the AI business.
- Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.
- Numbers worked out from the inputs are fine if you say how you got them; do not make your own forecasts.
- A dash means the figure is not available, not zero.
- Write in complete sentences, without a summary rating or label.
- Do not compare the company with others, and do not assess valuation, financial status or whether the company belongs on the watchlist.
- Do not use the `|` character in a cell.

---

## Financial status

**Financial status** asks one question: can the company keep funding its own growth from the cash its business generates, in good times and in a downturn? Answer it in three parts, each built on the one before: how much the company reinvests and whether its own cash pays for it; how dependable that cash is; and when the cash falls short, what fills the gap and whether it could hold up in a downturn. No single figure answers any part alone, and each one changes how the others should be read.

**How much it reinvests, and whether its own cash pays for it**
- **Start with whether operations generate cash.** OCF margin is the cash the business generates from operations as a share of sales. It is harder to dress up than earnings: a company can flatter its profits with accounting choices, but not its cash. Negative OCF means the business itself is consuming cash and has to be funded from cash on hand, new debt or new shares.
- **Then see how much of it goes back into the business.** FCF margin is what remains after capital spending, so the gap between OCF and FCF is how much the company is reinvesting in equipment, facilities and capacity. Heavy investment funded by strong operating cash is very different from operating cash burn: a company with strong OCF and negative FCF is choosing to invest from a position of strength, while a company with negative OCF has no such choice. Capital intensity differs by industry. A manufacturer or infrastructure company has to spend more on equipment to grow than a software company, so a thin FCF margin is not weakness on its own if OCF is healthy. The gap shows capital spending only. Spending on research and development is already taken out of OCF, and acquisitions do not appear in it, so a small gap does not mean a company is not investing. Where the filing passages say what the capital spending is for, say so.
- **Then see whether it is investing to grow or to maintain.** CapEx/D&A compares capital spending with depreciation, and is displayed as a percentage (150% means 1.5x). Below 1.0x, the company is spending less than its assets are depreciating: either an asset-light business model or underinvestment that will eventually impair competitiveness. Around 1.0x is maintenance mode, replacing assets roughly as they wear out. Above 1.5x is active growth investment beyond replacement: acceptable, even desirable, if returns on that investment are strong, and concerning if sustained high capital spending isn't translating into revenue or margin growth. Large acquisitions raise D&A through the amortization of acquired intangibles, which makes the ratio appear artificially low; capital spending as a share of sales is then the cleaner measure.
- **Then see how much of that cash is real.** Stock-based compensation pays employees in shares instead of cash, so it is a real cost that OCF and FCF do not show: it is added back to operating cash flow. SBC as a share of sales is how much of the cash flow depends on paying people in stock. Where it is large compared with FCF, FCF minus SBC is a truer measure of what the business generates for its owners, and it may be small or negative even when FCF looks strong. A company can keep its share count flat by spending cash on buybacks to offset the dilution, in which case the dilution does not show in the share count but the cash is still spent.

**How dependable that cash is**
- **Check whether it is consistent.** The last five fiscal years of FCF margin show whether today's figure is typical, improving, or an unusual year. Steady positive FCF is the sign of a self-funding business. A single year can be distorted by a one-off, such as a large settlement or a termination fee received, so read the history as a pattern. Fewer than five years usually means a recent listing.
- **Then ask whether today's cash flow rests on temporary margins.** Gross margin vs 5-yr low shows how far gross margin over the last four quarters is above its lowest yearly level of the last five years. Where fewer than five years are available, the figure says how many it covers. If it is far above, part of today's cash flow may come from conditions such as a shortage, and the company may look stronger than it would be once margins fall back. Ask whether it could still afford its current level of investment then. The five-year low can be an unusually weak year, so treat a large gap as a possible sign, not proof. The full statements, which go back about ten years, show how today's margin compares with a longer history and whether the five-year low was unusually low or high. A negative figure means margins are below every recent yearly level.
- **Then ask whether today's cash flow rests on customer prepayments.** If deferred revenue on the balance sheet has risen sharply over the year, part of today's operating cash may be customers paying in advance. For a business that sells equipment or builds projects, these prepayments can reverse as the orders are delivered, so today's cash flow may overstate what is normal. For a software or subscription business, deferred revenue grows normally as it bills customers in advance, and a rise is not a warning sign. Deferred revenue in the full statements can be missing or wrong, so customer deposits or advance payments in the filing passages are worth checking too.

**When the cash falls short, what fills the gap, and whether it could hold up in a downturn**
- **See whether the gap is filled by issuing stock.** Share count change is the change in basic weighted shares over the year. A clear rise while cash flow is weak suggests the company is funding itself by selling shares. A rise while cash flow is strong more likely comes from stock compensation, which the SBC figure shows, or an acquisition paid in stock. A large jump around an IPO in the past year reflects the listing, not ongoing dilution. A fall means buybacks.
- **See whether acquisitions explain a change in debt or shares.** Where the statements show spending on acquisitions, say how much and how it was paid for: from cash, with new debt, or with new shares. This often explains a jump in debt or share count.
- **Then judge whether it could carry its debt in a downturn.** Debt / OCF is how many years of operating cash flow would repay all its debt: under 3 years is strong, 3 to 6 moderate, over 6 weak. Net debt or net cash shows whether its cash would cover the debt anyway; a company with net cash is protected even if its cash flow falls. Net debt counts cash and short-term investments together, and the figure shows each separately. Short-term investments are usually bonds and bills that can be turned into cash quickly, but they can include stakes in public companies, whose value can swing. Where they are large, look at how much of the cushion is cash and how much is short-term investments. Debt matters more in a downturn, because the payments continue while revenue falls. When OCF is negative, Debt / OCF cannot be calculated, so the cash on hand, and how long it would last, become the question. Cash runway is how many years cash and short-term investments would cover the current rate of free cash outflow, where FCF is negative; where FCF is positive it shows n/a. A short runway means the company will need to raise money or slow its investment. For a company investing heavily from strong OCF, raising money is usually a choice rather than a strain; for one with negative OCF, it is a dependence. It assumes the last four quarters' cash outflow continues, which can change quickly in a fast-growing company, and it leaves out credit lines the company has not drawn, so treat it as a rough guide. Where the filing passages show that a few customers account for a large share of sales, say how losing one would affect cash flow and the ability to carry the debt.

**End with the overall judgment,** covering the three parts: how much the company reinvests and whether it pays for that itself, how dependable that cash is, and what fills any gap and how well it would hold up in a downturn, and why.

### Inputs
- The company's row in `AI Watchlist/scratch/Financial status.md`: OCF margin (TTM), FCF margin (TTM), Capex (% of sales, TTM), CapEx / D&A, SBC (% of sales, TTM), FCF margin (last 5 FY), Share count change (YoY), Debt / OCF, Net debt or net cash, Cash runway, Gross margin vs 5-yr low. `AI Watchlist/scratch/{SYMBOL}_numbers.md` says how each is calculated.
- `AI Watchlist/scratch/{SYMBOL}_filings.md`: filing passages.
- `AI Watchlist/scratch/{SYMBOL}_statements.json`: the full income statements, balance sheets and cash flow statements (annual and quarterly), including acquisition spending and deferred revenue. Read them when a figure needs explaining, such as an unexplained change in share count or debt.

### Output
Write **Financial status** into the company's row in `AI Watchlist/scratch/Financial status.md`: a paragraph or two, usually about 200-300 words (longer if the company genuinely needs it), working through the three parts above and ending with the overall judgment. State the figures you rely on.

### Common mistakes to avoid
- Judging financial status on the company's size rather than its figures.
- Treating a low gross margin as weakness. A low gross margin reflects the business model, so it is not a reason to mark a company down.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Inferences are fine if they are reasonable, supported by the inputs and worded as inferences.
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
- A dash means the figure is not available, not zero.
- Total debt includes lease liabilities, so a company with large leases can show debt without having borrowed.
- Net debt or net cash is in the company's reporting currency, shown in brackets with the split between cash and short-term investments; do not convert it.
- Write in complete sentences, without a summary rating or label.
- Do not compare the company with others, and do not assess growth, valuation or whether the company belongs on the watchlist.
- Do not use the `|` character in a cell.

---

## Valuation

**Valuation** asks one question: how much of the expected growth is already in the price? We want companies where the price does not already reflect all of it. Answer it by working through the figures together. No single figure answers it alone, and each one changes how the others should be read.

**Start with what the market is paying.** EV/sales and P/E show how much investors pay for each dollar of sales and of earnings. EV/sales leads, because every company has it. P/E is blank when net income is zero or negative, and can be very high when earnings are thin or a company has only just turned profitable, so use it alongside EV/sales where earnings are meaningful. P/E is the market cap over the last four quarters' reported (GAAP) net income, both in US dollars, so acquisition costs or one-off charges can push it up. On their own, the multiples only describe the price. What matters is what that price is buying.

**Then set the price against the growth.** The Potential growth read says how much growth is expected and how much is still ahead. A high multiple can be justified when exceptional growth is still ahead. When the growth is modest, or is already showing in sales with little more ahead, the same multiple means the price already counts most of that growth. Extreme multiples leave little room for a shortfall, even when growth is strong.

**Then check whether today's margins make the multiples misleading.** The multiples are measured at today's margins, so where margins are far from their usual level, the multiples can mislead: well above it, they look cheaper than they would at normal margins; well below it, more expensive. Gross margin vs 5-yr low shows how far the last four quarters' gross margin is above its lowest yearly level of the last five years; a negative figure means it is below all of them. Where fewer than five years are available, the figure says how many it covers. The five-year low may itself have been an unusual year, abnormally low or high, so check today's margin against the longer history in the full statements, which go back about ten years.

**Then look at how the market got here.** The 1-year price change and the distance from the 52-week high show how far the price has already moved, and News Sentiment gives the market's explanation, which is not necessarily the cause. Read together with the growth, they show whether a move reflects mood or a real change in the business:
- **A large fall with growth still intact and pessimistic sentiment** may mean the price has fallen behind the business.
- **A large fall that comes with weakening growth** may be justified.
- **A large rise with optimistic sentiment** may mean much is already priced in.

**End with the overall judgment:** how much of the expected growth appears to be in the price, and why.

### Inputs
- The company's row in `AI Watchlist/scratch/Valuation.md`: EV/sales, P/E, 1-yr price change, vs 52-week high, Gross margin vs 5-yr low, News Sentiment, Potential growth.
- `AI Watchlist/scratch/{SYMBOL}_statements.json`: the full statements. Read them when a figure needs explaining.

### Output
Write **Valuation** into the company's row in `AI Watchlist/scratch/Valuation.md`: a paragraph or two, usually about 200-300 words (longer if the company genuinely needs it), working through the guidance above and ending with the overall judgment. State the figures you rely on.

### Common mistakes to avoid
- Judging a multiple without regard to the kind of business. A multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.

### Rules
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'.
- Inferences are fine if they are reasonable, supported by the inputs and worded as inferences.
- The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found.
- A dash means the figure is not available, not zero.
- The news may predate the prices in the numbers file. Where they differ, use the input figures for anything priced, and the news for context and reasons.
- Multiples worked out from the inputs, such as EV/sales on annualized latest-quarter revenue, are fine alongside the given figures if you say how you got them. They do not replace the given figures.
- Write in complete sentences, without a summary rating or label.
- Do not compare the company with others, and do not assess financial status or whether the company belongs on the watchlist.
- Do not use the `|` character in a cell.

---

## Overall case

**Overall case** asks one question: is this company worth prioritizing as a candidate for a deep dive, and why?

Everything revolves around growth. Potential growth is the growth itself: how much is expected over the next 1-2 years, and how much of it is still ahead rather than already visible. It carries the most weight. The other two reads are the context for that growth:
- **Valuation** is what the price already pays for it. A price above average is acceptable only when the growth still ahead clearly supports it.
- **Financial status** is whether the company can sustain it, funding it from the cash its business generates.

Write three paragraphs:
- **The case for:** what in the reads makes the company worth prioritizing, if anything.
- **The case against:** what holds it back.
- **What it hinges on:** a short third paragraph beginning "What it hinges on", naming the one or two things the decision turns on. Do not make the decision itself.

### Inputs
- The company's row in `AI Watchlist/scratch/Overall case.md`: Potential growth, Valuation, Financial status.

### Output
Write **Overall case** into the company's row in `AI Watchlist/scratch/Overall case.md`: three paragraphs, about 200-300 words in all: the case for, the case against, and what it hinges on.

### Considerations
- Read Potential growth, Valuation and Financial status together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
- Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. The reads draw on three months of news, which covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information; judge it on growth, price and staying power.
- Holding concentration against a company. A small company growing fast usually depends on one product or a few customers; that is how it grows. It is a risk the price should compensate for, not a reason to hold it back.
- Excluding a company for stock pay alone. Stock pay is a real cost to set against the growth; it decides a call only when it overwhelms free cash flow and the growth does not cover it.
- Excluding a company for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.

### Rules
- Base the read on the three input reads. Do not redo them; mark any inference as an inference.
- Cite the input reads' own conclusions rather than redoing them, but weigh them against each other where they pull in different directions.
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'. Where an input read marks a point as background knowledge, keep the marking when you use it.
- Where a single unverified news item decides the case (a probe, a deal, a premium), say so, so it can be verified.
- If the reads show little growth still ahead, say so plainly as a description, for example "the reads show little growth still ahead, so the case for is thin." Do not go further and say whether the company should be prioritized.
- Do not say whether the company should be prioritized, and do not give a rating or label.
- Write in complete sentences.
- Do not compare the company with others.
- Do not use the `|` character in a cell.
