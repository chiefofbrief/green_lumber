# AI Watchlist

A watchlist of publicly traded AI companies, grouped into tiers. The full reads for each company are in `AI Watchlist Full Profiles.md`.

All data is from November 2026.

Tracking columns updated: 2026-11-30

## Updating the tracking columns
- Run `python3 "scripts/screener scripts/update_watchlist_tracking.py"` from the repository root, with `FMP_API_KEY` set
- The only input is each company's Last update date
- For every company in the summary table, it fetches from FMP
  - `historical-price-eod/light`, for the close on the Last update date (or the last close before it)
  - `quote`, for the latest price
  - `earnings`, for past and upcoming report dates
- It rewrites Change since update and Next earnings, and the tracking date at the top, and changes nothing else
- It then prints the companies that need new reads, and why
  - Earnings reported since the Last update date, so Current growth, Financial status and Valuation need rerunning
  - Price moved more than 15% either way since the Last update date, so Valuation needs rerunning
- When a company's reads are rerun, set its Last update to that date

## Data sources

All raw data comes from the Financial Modeling Prep (FMP) API. Each endpoint is called as `https://financialmodelingprep.com/stable/` plus the endpoint name, with `?symbol=TICKER` and any period or limit shown, for example `https://financialmodelingprep.com/stable/income-statement?symbol=AAPL&period=quarter&limit=12`.

### Screener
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

### Prices
Fetched at a set closing date.
- `quote`
  - Price, market cap and 52-week high
- `stock-price-change`
  - 1-year price change
- Calculated from the above
  - EV/sales and P/E recomputed at that price, using the screener's sales, net income, debt and cash
  - Distance from the 52-week high

### Financial statements
Fetched by the stock script `numbers.py`.
- `income-statement`, `balance-sheet-statement` and `cash-flow-statement`, annual (last 10 years) and quarterly (last 20 quarters for the income statement, last 8 for the others)
- Calculated from them, over the last four quarters (the last two half-years for companies that report half-yearly)
  - OCF margin, operating cash flow over sales
  - FCF margin, free cash flow over sales
  - SBC as % of sales, stock-based compensation over sales
  - FCF margin for each of the last five fiscal years
  - Share count change, basic weighted shares in the latest quarter against the same quarter a year earlier
  - Debt / OCF, total debt in the latest quarter over trailing operating cash flow
  - Net debt or net cash, total debt minus cash and short-term investments, in the company's reporting currency

### News
Fetched by the stock script `news.py`.
- `news/stock`
  - Articles by symbol, in three 30-day windows covering three months

## Context files
These are reference documents the reads drew on for context, not data.
- `AI Sub-Sectors.md`
  - The AI sub-sectors, what each covers, and where its growth (Upside) and risks lie
- `AI Scenarios.md`
  - A base and a pessimistic scenario for the AI buildout, with how each sub-sector fares in them

## Intermediate reads
Reads that other reads were built on. They are not in either final file.
- **News AI**
  - What the news says the company is doing in AI
  - Built from the news articles
- **News Sentiment**
  - What tone the coverage takes, and why
  - Built from the news articles
- **AI Role**
  - What the company does in AI, its products and customers, and how much of the business it is
  - Built from the company description (screener) and News AI
  - Context from `AI Sub-Sectors.md`
- **Current growth**
  - How fast sales are growing now, and whether growth is speeding up or slowing down
  - Built from the four growth figures and the gross margin vs 5-year low (screener)

## Fields in the summary table

### Sub-sectors
The AI sub-sectors the company belongs to.
- Raw data
  - Company description (screener)
- Earlier reads
  - News AI
- Context
  - `AI Sub-Sectors.md`

### Tier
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

### Tier reason
Why the company is in its tier, naming both sides.
- Earlier reads
  - The same as Tier

### Origin
How the company entered the watchlist, before tiering. A record, not a judgment of quality.
- **Composite top 30**, **Scenario Shortlist**, **Sub-sector Shortlist top 10**
  - From the shortlists of an earlier screening pipeline
- **Manual add, from Candidate files**
  - Added by judgment from that pipeline's candidate lists
- **Manual add, outside Candidate files**
  - Added by hand, not drawn from the candidate lists

### Last update
The date the company's reads were last written.
- Set by whoever reruns the reads

### Change since update
How far the price has moved since the Last update date.
- Raw data
  - The latest price from `quote`, against the close on the Last update date from `historical-price-eod/light`
- Updated by the tracking script

### Next earnings
The company's next scheduled earnings report.
- Raw data
  - The earliest report date on or after the update date, from `earnings`
- Updated by the tracking script

## Fields in the full profiles

### Overall case
Is this company worth prioritizing as a candidate for a deep dive, and why? It gives the case for, the case against, and what the case hinges on, without deciding.
- Earlier reads
  - Potential growth
  - Valuation
  - Financial status
  - Downturn exposure

### Potential growth
What growth is expected over the next 1-2 years, and how much of it is still ahead rather than already visible?
- Raw data
  - Trailing sales and market cap (screener)
- Earlier reads
  - Sub-sectors
  - AI Role
  - Current growth
- Context
  - The Upside section of each of the company's sub-sectors in `AI Sub-Sectors.md`

### Valuation
How much of the expected growth is already in the price?
- Raw data
  - EV/sales and P/E (prices)
  - 1-year price change and distance from the 52-week high (prices)
  - Gross margin vs 5-year low (screener)
- Earlier reads
  - News Sentiment
  - Potential growth

### Financial status
Can the company sustain its growth from the cash its business generates, in good times and in a downturn?
- Raw data
  - OCF margin and FCF margin (financial statements)
  - SBC as % of sales (financial statements)
  - FCF margin for each of the last five fiscal years (financial statements)
  - Share count change (financial statements)
  - Debt / OCF (financial statements)
  - Net debt or net cash (financial statements)
  - Gross margin vs 5-year low (screener)

### Downturn exposure
If the pessimistic scenario comes to pass, how much of the company's demand and earnings is at risk, and what cushions it?
- Raw data
  - Gross margin vs 5-year low (screener)
- Earlier reads
  - Sub-sectors
  - AI Role
  - Current growth
- Context
  - The pessimistic scenario in `AI Scenarios.md`

## Summary table

| Symbol | Company | Sub-sectors | Tier | Tier reason | Origin | Last update | Change since update | Next earnings |
|---|---|---|---|---|---|---|---|---|
| AEHR | Aehr Test Systems | wafers | Strong | Revenue guided to nearly triple and mostly covered by backlog, at roughly half its trailing 17x sales on that guidance, with no debt and cash large relative to its burn; dependence on one hyperscaler program is weighed against a price that does not assume the program works, and its staying power holds while it waits. | Manual add, from Candidate files | 2026-11-25 | +5.2% | 2027-02-04 |
| AEIS | Advanced Energy Industries, Inc. | electrical, wafers | Strong | Growth accelerating to 50% from AI rack power and chip-equipment power, with operating margin doubling on volume while gross margin stays near its low, at about 2.9x run-rate sales and a steady self-funding record. Both markets follow the buildout and current FCF is thin while working capital builds, but cash roughly covers its debt and the low price absorbs the downturn exposure; the same profile as Vertiv, which is strong. | Manual add, from Candidate files | 2026-11-25 | +5.1% | 2027-02-10 |
| ALAB | Astera Labs, Inc. Common Stock | networking | Strong | Guidance about 90% above trailing sales with newer products ahead and $1.4B net cash, at about 10x guided sales, full but not extreme and close to Arista; heavy downturn exposure is shared by the AI hardware names in strong, and its few customers are weighed against the price. | Sub-sector Shortlist top 10 | 2026-11-20 | +14.7% | 2027-02-09 |
| AMAT | Applied Materials, Inc. | wafers, memory | Strong | Growth only recently arrived (53% in the latest quarter) with systems guided up more than 40% and packaging more than 70%, at about 5.7x run-rate sales and 24x earnings, self-funding with net cash and margins near normal. Cyclicality is real, but the price already reflects a fall in mood. | Composite top 30 | 2026-11-20 | +6.4% | 2027-02-11 |
| ANET | Arista Networks, Inc. | networking | Strong | Growth of 40-58% and still accelerating, already above its 2026 outlook, with a 42% FCF margin, no debt and $14.4B net cash; about 11x its 2027 target is full but not many years of growth at this level and quality, and concentration in a few cloud buyers is weighed against that price, not held against it. | Composite top 30 | 2026-11-20 | +4.2% | 2027-02-11 |
| APH | Amphenol Corporation | networking, electrical | Strong | Organic growth of 37% with AI about a third of sales and orders above revenue, at about 29x earnings and a 15.5% FCF margin; the acquisition debt (Debt / OCF 2.8 years) is still in the strong range. | Composite top 30 | 2026-11-20 | +7.7% | 2027-01-27 |
| APP | AppLovin Corporation | data | Strong | About 50% growth from its own AXON model, about 60% FCF after stock pay and about 21x earnings; the unresolved class action goes to whether model gains continue, a known risk the price already carries. | Scenario Shortlist | 2026-11-20 | +14.6% | 2027-02-10 |
| ASMIY | ASM International N.V. | wafers, memory | Strong | 2027 revenue guided at least about 40% above trailing sales from deposition equipment leading-edge chips need more of, at about 5x sales on that guidance, with FCF rising every year and net cash; the latest jump is flattered by an easy comparison and the guidance is the company's own, but that does not undercut it. | Sub-sector Shortlist top 10 | 2026-11-20 | -1.8% | 2027-02-23 |
| ASML | ASML Holding N.V. | wafers, memory | Strong | Sole EUV maker, sold out through 2028 with higher prices from 2027 and the guided run rate well above trailing sales; about 7x run-rate sales is supported by that visibility, steady cash and large net cash. | Scenario Shortlist | 2026-11-20 | +4.7% | 2027-01-27 |
| ATEYY | Advantest Corporation | wafers, memory | Strong | Re-accelerating growth of 49-78% in AI chip and HBM testing, 32% FCF and net cash, at reasonable multiples after a 48% fall; margins above their low are real, but it is the same profile as Teradyne and Nova, and the missing backlog figures are thin coverage, not evidence against. | Sub-sector Shortlist top 10 | 2026-11-20 | +18.4% | 2027-01-27 |
| AVGO | Broadcom Inc. | processors, networking | Strong | AI revenue roughly doubling, $179B of obligations (about twice sales) and 44% FCF, at about 12.6x run-rate sales, moderate if the outlook holds; concentration in a few buyers is weighed against a price that is not stretched. The read's November 20 report of Google cutting about 1 million chips from its 2027 plans could not be confirmed (web check, November 30, 2026). The real risk found is gradual share loss as Google adds Marvell and MediaTek, set against an agreement reported to run through 2031 and Google TPU shipments projected to rise from about 4.3 million in 2026 to about 10 million in 2027. | Composite top 30 | 2026-11-20 | +2.6% | 2026-12-09 |
| CIEN | Ciena Corporation | networking | Strong | Long-distance links between data centers with at least 30% growth guided and a backlog heading above $10B, at about 5.1x sales. The inputs show $2.4B net cash while the cash flow statements show about $1.73B of debt issued in August, so the balance sheet may be weaker than it looks; it does not change the call. | Sub-sector Shortlist top 10 | 2026-11-20 | +9.5% | 2026-12-10 |
| CLS | Celestica Inc. | racks, networking | Strong | Volume growth of 62-83%, already above 2026 guidance, at 1.2x sales and 20x earnings with net cash; concentration and thin assembly margins are absorbed by the low price. | Composite top 30 | 2026-11-20 | +0.8% | 2027-01-27 |
| CRDO | Credo Technology Group Holding Ltd | networking | Strong | Growth of 115-165% with a fiscal 2027 target above 85% and optical revenue ahead, at a moderate 8.6x run-rate sales and 35x earnings; the same reasoning as Astera, and net cash from a share issue does not weaken its staying power. | Sub-sector Shortlist top 10 | 2026-11-20 | +15.7% | 2026-12-01 |
| DOCN | DigitalOcean Holdings, Inc. | runtime | Strong | Growth of about 40% accelerating to a guided 60% or more in 2027, at about 7.5x run-rate sales and roughly 5x 2027 sales on that guidance, with margins below their low so the multiples are not flattered. The capacity is already financed (a $725M equipment facility, leases and completed debt-for-equity swaps) and FCF after SBC is near breakeven (about -4%), so it is not dependent on money it may not get; lease payments and start-up customers are real downturn risks that the growth and price outweigh. | Manual add, from Candidate files | 2026-11-25 | +2.5% | 2027-02-23 |
| ECG | Everus Construction Group, Inc. | electrical, cooling | Strong | A contractor growing 33-40% with about a year of backlog and raised guidance, at about 13.5x earnings after a 55% fall; the missing data-center share is thin coverage, not evidence against, and thin cash flow is a caveat the low price absorbs. | Sub-sector Shortlist top 10 | 2026-11-20 | +5.5% | 2027-02-23 |
| EME | EMCOR Group, Inc. | electrical, cooling | Strong | Organic growth accelerating to 25%, obligations up 47%, net cash and about 17x earnings; the risk of margins falling back is real but does not seriously undercut the case at that price. | Composite top 30 | 2026-11-20 | +5.2% | 2027-02-25 |
| ETN | Eaton Corporation plc | electrical, cooling | Strong | Organic growth of 19% and accelerating, with orders and backlog well ahead of revenue (Global backlog up 121%) and gross margin only 2.9pp above its low. The full-looking 31x earnings is inflated by acquisitions (per the Valuation read), and the debt (Debt / OCF 4.3 years) is covered by steady, improving cash. | Composite top 30 | 2026-11-20 | +4.7% | 2027-02-02 |
| FIG | Figma, Inc. | tools | Strong | Growth in the low-to-mid 40s at about 3.9x sales after an 85% fall, with $1.6B net cash and positive reported FCF; stock pay is about three times FCF, but growth this fast at this price covers it, and part is likely a one-time surge around its 2025 listing. | Scenario Shortlist | 2026-11-20 | +12.3% | 2027-02-17 |
| FIX | Comfort Systems USA, Inc. | cooling, electrical | Strong | Mostly organic growth (same-store up 46%), a backlog that nearly doubled to about 1.4 years of sales, about 22x earnings and $1.8B net cash; the margin risk is a caveat, not undercutting. | Composite top 30 | 2026-11-20 | +8.3% | 2027-02-18 |
| FN | Fabrinet | networking | Strong | Accelerating volume growth (43-51%, data center up 78%) in optical links, with gross margin at the bottom of its range so the growth is not pricing, at about 21x earnings after a 62% fall, with net cash. Concentration in a few hyperscalers and exposure in the optical links that slow most are real, and FCF is negative while it builds inventory and capacity, but the low price absorbs much of that; the same profile as Celestica, which is strong. | Sub-sector Shortlist top 10 | 2026-11-20 | +7.9% | 2027-02-01 |
| GEV | GE Vernova Inc. | power, electrical | Strong | A $197B backlog (about 4.5 years of sales) being delivered at pricing about 50% higher, at about 3.9x sales with $13.9B net cash; the low P/E overstates the cheapness, but EV/sales alone leaves room. | Composite top 30 | 2026-11-20 | +5.1% | 2027-01-27 |
| GOOG | Alphabet Inc. | data, processors, runtime, tools, trust | Strong | Accelerating growth with AI both visible (Cloud +82%, $514B backlog) and ahead (TPUs), at a price the Valuation read finds low. The outside capital is raised alongside large net cash and strong operating cash, so staying power is not in doubt; Anthropic concentration is a real but not overriding risk. | Composite top 30 | 2026-11-20 | +3.2% | 2027-02-03 |
| HUBB | Hubbell Incorporated | electrical | Strong | Growth turned from flat to 25%, with data center sales up more than 80% and utility backlog building, at about 3.5x run-rate sales; acquisitions blur the organic rate but do not exclude it, and Debt / OCF of 4.6 years is high but temporary and covered by improving cash. | Scenario Shortlist | 2026-11-20 | +7.5% | 2027-02-02 |
| IESC | IES Holdings, Inc. | electrical, networking | Strong | Accelerating data center work (about 40%) at about 13.8x earnings with net cash and minimal debt; margins well above their low are the risk, but it is the same profile as Everus and the low price absorbs it. | Sub-sector Shortlist top 10 | 2026-11-20 | +14.5% | 2027-01-29 |
| INOD | Innodata Inc. | data | Strong | Re-accelerating growth of 47-53% with guidance raised to 42% or more, at about 20x earnings and 2.3x sales, with 25% FCF after stock pay and net cash; its largest customer ending a program is concentration weighed against a price that already assumes more losses. | Sub-sector Shortlist top 10 | 2026-11-20 | +16.1% | 2027-02-25 |
| KVYO | Klaviyo, Inc. | data, tools | Strong | About 25% growth at about 3.9x sales, a price that assumes growth slowing well below that, with the agent upside unpriced, steady cash and net cash; judged on its level, growth easing from about 32% is still strong growth. | Manual add, outside Candidate files | 2026-11-20 | +6.5% | 2027-02-09 |
| LRCX | Lam Research Corporation | wafers, memory | Strong | Growth limited by delivery, with guidance about a third above trailing sales, at about 6.5-7x run-rate sales with net cash; near-peak margins and an expected fall in China are real but do not outweigh growth this far ahead. | Composite top 30 | 2026-11-20 | +5.1% | 2027-01-27 |
| MDB | MongoDB, Inc. | data | Strong | Growth accelerating to about 30%, positioned for agent memory and retrieval, at about 7x run-rate sales with $2.4B net cash; stock pay is heavy (FCF after SBC near 3.7%) but 30% growth covers it, and the CEO's exit is a real risk, not a reason to exclude. | Scenario Shortlist | 2026-11-20 | +12.0% | 2026-12-01 |
| MELI | MercadoLibre, Inc. | data, tools | Strong | Volume growth of 45-47% at about 1.9x sales, with profits at a trough the price already assumes, cash rising for five years and little at risk. Its proprietary marketplace, payments and credit data is the kind the Data Upside says holders can build models on, and AI that improves lending and commerce is upside the price gives no credit for; thin AI coverage is not evidence against. The real risks are margins staying low and regional credit, which the price absorbs. | Scenario Shortlist | 2026-11-20 | +13.1% | 2027-02-23 |
| MKSI | MKS Inc. | wafers | Strong | Growth accelerating to 43% with Q4 guidance above trailing sales, at about 2.7x sales and 20.6x earnings after a 59% fall; it has funded itself every year and is paying down debt, so Debt / OCF of 5.5 years with about $1.4B to refinance is a real risk but not the staying-power problem that rules a company out, and the low price absorbs the rest. | Manual add, from Candidate files | 2026-11-25 | +3.1% | 2027-02-16 |
| MSFT | Microsoft Corporation | runtime, processors, tools, trust, data | Strong | Azure growing 48% with a $677B backlog, capacity-limited, and capex funded entirely from its own cash; total growth is a steady 18% at about 25x earnings, a full price that still leaves room, with the Azure backlog and Copilot only partly priced. | Composite top 30 | 2026-11-20 | +1.7% | 2027-01-27 |
| MU | Micron Technology, Inc. | memory | Strong | Extraordinary growth with about half of volume under take-or-pay contracts and 2027 prices negotiated higher, at about 2.6-2.9x run-rate sales and 7.9x earnings with $38B net cash; earnings rest on shortage pricing, but the price already assumes a substantial fall and the contracts and cash mean it survives one. | Composite top 30 | 2026-11-20 | +8.8% | 2026-12-23 |
| NOW | ServiceNow, Inc. | tools, trust, data | Strong | Steady 21% growth on a platform agents still have to use, at about 6.1x sales measured at margins below their low, with very steady cash; the AI contract target (about 11% of sales) and usage billing are well-grounded growth the price gives little credit to. The fear that agents disrupt software is a real risk that current figures do not show. | Composite top 30 | 2026-11-20 | +5.9% | 2027-01-27 |
| NVDA | NVIDIA Corporation | processors, networking, racks, runtime | Strong | Growth still accelerating on a huge base (guidance 43% above trailing sales), a price the Valuation read finds low, and exceptional finances. The SEC probe is reported (WSJ, November 17, 2026) but unconfirmed, and reports tie it to disclosures about Asian sales after the CEO's exit, not to whether the revenue is real; a serious governance risk to watch, but not enough to undercut the case. Margin durability and buyer concentration are real but carried by the growth. | Composite top 30 | 2026-11-25 | +0.8% | 2027-02-24 |
| NVMI | Nova Ltd. | memory, wafers | Strong | Metrology for HBM, packaging and advanced logic with growth turning back up to 28%, at normal margins and about 7.9x run-rate sales, self-funding with net cash; the equipment cycle does not outweigh the growth. | Manual add, from Candidate files | 2026-11-25 | +4.0% | 2027-02-18 |
| NVT | nVent Electric plc | electrical, cooling, racks | Strong | Volume growth of 44-48% (39% organic guided) across cooling, power distribution and enclosures, at about 3.3x sales and 24x earnings, with FCF positive every year; rising costs and moderate debt do not undercut it. | Composite top 30 | 2026-11-20 | +5.5% | 2027-02-05 |
| P | Everpure, Inc. | memory | Strong | Revenue up 51% (product up 77%), about 4.3x sales on its fiscal 2028 target, recurring ARR growing 20% and net cash; two large customers are weighed against that price, and stock pay exceeds FCF but 40-50% growth covers it. Margin pressure from price cuts is real but does not undercut the case. | Manual add, from Candidate files | 2026-11-25 | +7.1% | 2027-02-24 |
| RDDT | Reddit, Inc. | data | Strong | Growth of 53-62% at 16.6x earnings, about 26% FCF after stock pay, net cash and little downturn exposure; the price already assumes a lasting traffic loss and growth is still above 50%. The 13% traffic decline comes from one third-party source (Similarweb) and is the main risk to this call. | Scenario Shortlist | 2026-11-20 | +10.0% | 2027-02-04 |
| RMBS | Rambus Inc. | memory | Strong | Interface chips in nearly every next-generation server memory module, steady growth of about 22%, about 39% FCF and net cash, at about 7.6x sales after a 60% fall; margin pressure is real but royalties cushion it. | Manual add, from Candidate files | 2026-11-25 | +6.6% | 2027-02-01 |
| SKHY | SK hynix Inc. | memory | Strong | HBM leader (about 50% share in Q2 2026) with contracts to 2030, at about 3.3x sales and 5.2x earnings with large net cash; the same reasoning as Micron. The ADR trades about 30-40% above the Seoul shares (verified), so a US buyer pays more, but the multiples stay very low even with it; a question of how to own it, not a reason to hold it back. | Composite top 30 | 2026-11-20 | +15.4% | 2027-01-28 |
| SMERY | Siemens Energy AG | power, electrical | Strong | A EUR 162B backlog (more than three years of sales) sets growth by delivery, now accelerating to 23%, at about 2x sales with EUR 9.8B net cash; margins well above their low and cash helped by down payments are real, but the higher-priced backlog supports them. | Scenario Shortlist | 2026-11-20 | +2.7% | 2027-02-10 |
| STX | Seagate Technology Holdings plc | memory | Strong | Data center demand outrunning supply, with most capacity allocated under agreements through 2028, about 30% FCF and debt repaid to Debt / OCF of 0.5 years; shortage pricing is the risk, but the price already assumes it normalizes. The same reasoning as Micron. | Manual add, from Candidate files | 2026-11-25 | +7.9% | 2027-01-27 |
| TEAM | Atlassian Corporation | tools | Strong | Underlying growth of about 18-25% (cloud about 25.5%, subscription ARR about 18%) at a fair 4.9x sales, with the 13% headline partly a Data Center timing effect; stock pay roughly equals free cash flow, far less than Figma's, and growth at this level covers it. | Scenario Shortlist | 2026-11-20 | +8.4% | 2027-02-04 |
| TER | Teradyne, Inc. | wafers, memory | Strong | AI over 60% of revenue and growth near 70-75%, at about 23x near-normal earnings with positive FCF and net cash; the latest quarter slightly below the trailing rate is still very fast growth, and the price assumes a sharp slowdown. | Composite top 30 | 2026-11-20 | +8.9% | 2027-01-27 |
| TSEM | Tower Semiconductor Ltd. | networking | Strong | The leading silicon photonics foundry, with $1.3B of 2027 contracts and prepayments behind the ramp, at about 5x run-rate sales with $1.3B net cash; underlying cash flow is thin (about -5% without prepayments), but the net cash covers the build. | Manual add, from Candidate files | 2026-11-25 | +6.7% | 2027-02-10 |
| TSM | Taiwan Semiconductor Manufacturing Company Limited | wafers | Strong | Central to nearly every leading AI chip, with growth limited by capacity, at about 8.3x run-rate sales, funding heavy capex from its own cash with net cash; part of the margin is pricing and geopolitics is real, but concentrated capacity supports the pricing. | Composite top 30 | 2026-11-20 | +10.7% | 2027-01-21 |
| U | Unity Software Inc. | data | Strong | A turnaround led by its own AI ad model (strategic revenue up 59%, reported growth 32%), a first GAAP profit and about 28% FCF with cash above debt; at about 9x sales, roughly 32x free cash flow, the price is fair for that pace, and dependence on one driver is weighed against that price rather than held against it. | Manual add, outside Candidate files | 2026-11-20 | +12.4% | 2027-02-10 |
| VRT | Vertiv Holdings Co | cooling, electrical, racks | Strong | Almost entirely data center power and cooling, with orders more than doubled and the latest quarter up 61%, at about 3.7x run-rate sales with net cash; most of its demand is exposed in a downturn and margins are above normal, but the low price already discounts that. | Composite top 30 | 2026-11-20 | +7.5% | 2027-02-10 |
| WK | Workiva Inc. | tools, trust | Strong | Required reporting and compliance work growing about 17-19% with Q3 above guidance, at about 3x sales, a price that assumes a slowdown the figures do not show, with cash improving every year; unlike Dynatrace there is no sign of near-term weakening, and stock pay takes about half its cash flow but the growth covers it. | Manual add, from Candidate files | 2026-11-20 | +7.5% | 2027-02-18 |
| AAON | AAON, Inc. | cooling | Borderline | Large growth at a low price, but restated results and a material weakness in controls go to the reliability of the figures the case rests on, which seriously undercuts it until resolved. | Composite top 30 | 2026-11-20 | +0.9% | 2027-03-01 |
| ADSK | Autodesk, Inc. | data, tools | Borderline | Very strong finances and little risk, but the growth ahead is modest (mid-teens, partly a billing change) and its agentic products are not yet on sale, so not enough growth ahead for strong. | Manual add, from Candidate files | 2026-11-20 | +3.0% | 2027-02-25 |
| AMPL | Amplitude, Inc. | data | Borderline | About 25% growth at about 4.4x sales, but stock pay is three times free cash flow (about -16% after SBC) and 25% growth does not clearly cover it, and the stock is up 62% on the acceleration. | Manual add, from Candidate files | 2026-11-20 | +8.9% | 2027-02-17 |
| AXTI | AXT, Inc. | networking | Borderline | The same shortage question as Micron but weaker on every cushion: about 6.6x sales and 66x earnings, cash flow resting on one quarter of prepayments after five years of outflows, recent equity raises, and China exposure. | Manual add, from Candidate files | 2026-11-25 | +13.7% | 2027-02-18 |
| COHR | Coherent, Inc. | networking | Borderline | Growth accelerating to 50% at about 5x sales and profitable, but working capital absorbed about $1.6B, it relied on about $2B of new equity plus borrowing, and it carries $2.6B of net debt on a thin cash history (Financial status read), so in a downturn it depends on that working capital being released to service its debt; a real staying-power problem, unlike DigitalOcean's near-breakeven cash. | Manual add, from Candidate files | 2026-11-25 | +14.1% | 2027-02-03 |
| CRM | Salesforce, Inc. | tools, data, trust | Borderline | A strong position and a low price, but total growth is about 11% and AI at about 9% of sales has to become much larger to change that; agents eroding seat revenue is a risk to the core business itself, so the growth ahead is not yet meaningful enough for strong. | Composite top 30 | 2026-11-20 | +9.7% | 2026-12-02 |
| DT | Dynatrace, Inc. | trust | Borderline | About 17% growth at about 5.5x sales, a price that assumes a slowdown and leaves the AI upside unpriced, but net new ARR was flat last quarter after large deals slipped and guidance disappointed, a real near-term weakening the price may be reflecting; the same profile as Elastic and Atlassian. | Scenario Shortlist | 2026-11-20 | +9.2% | 2027-02-08 |
| ESTC | Elastic N.V. | data, trust, tools | Borderline | Commitments growing about 20% ahead of revenue, but revenue growth is still slowing to about 15% with guidance below forecasts, a real near-term weakening; the same as Dynatrace and Twilio. | Manual add, from Candidate files | 2026-11-20 | +12.7% | 2027-02-25 |
| FSLY | Fastly, Inc. | trust, runtime | Borderline | About 21% growth at about 3.2x sales, but it is not self-funding (about -12% after stock pay, positive for only about a year), margins are 14pp above their low, and 21% growth does not cover the stock pay. | Manual add, from Candidate files | 2026-11-20 | +10.9% | 2027-02-10 |
| LGN | Legence Corp. Class A Common stock | cooling, electrical | Borderline | Strong organic growth and a doubled backlog at about 1x 2027 sales, but its own guidance implies 2027 growth of only 8-15%; the company's guidance is the most direct evidence of the growth ahead, and the conflict holds it back until the backlog shows up in it. | Sub-sector Shortlist top 10 | 2026-11-20 | +7.7% | 2027-03-26 |
| MNDY | monday.com Ltd. | tools | Borderline | Very cheap at about 1.5x sales for about 19% growth, but the slowdown is real (weaker guidance, longer sales cycles) and AI is about 2.5% of sales. | Manual add, from Candidate files | 2026-11-20 | +6.3% | 2027-02-08 |
| NU | Nu Holdings Ltd. (Nubank) | data | Borderline | Revenue growth of 34-49% at about 15x earnings, with proprietary lending and payment data across about 143M customers that it is using to build its own models (the user's conversation with Nubank; not in the news inputs); thin AI coverage is not held against it. Kept borderline because of credit: rising late-stage delinquencies have been reported and Brazil carries political and credit risk, both going directly to the earnings the low P/E rests on, and as a bank its staying power cannot be judged from the inputs (no loan-loss, capital or deposit figures). | Manual add, outside Candidate files | 2026-11-25 | +4.4% | 2027-02-24 |
| PENG | Penguin Solutions, Inc. | memory, racks | Borderline | Very cheap at about 1x sales for about 40% guided growth, but it is borrowing to build inventory in a memory market that may be near its peak, its revenue moves with memory prices, and it has no net cash cushion like Micron's. | Manual add, from Candidate files | 2026-11-25 | +6.3% | 2027-01-05 |
| RBRK | Rubrik, Inc. | trust | Borderline | Strong growth (38-42%) with about 20% real FCF and net cash, but about 13x ARR without reported profits after a 58% rise is a high price that already pays for the agent products before they show as revenue; the price does not leave room. | Manual add, from Candidate files | 2026-11-20 | +5.8% | 2026-11-30 |
| SAIL | SailPoint, Inc. | trust, tools | Borderline | ARR growing 25% with a clear agent-identity opportunity, but about 9.7x ARR pays for an AI contribution that analysts say is so far replacing rather than adding to growth, and FCF after stock pay is near 1%. | Manual add, from Candidate files | 2026-11-20 | +10.3% | 2026-12-08 |
| SANM | Sanmina Corporation | racks | Borderline | Very cheap at about 10x fiscal 2027 earnings, but the organic growth rate cannot be established: the latest beat came from core manufacturing rather than AI, and guidance may still include a full year of ZT. The growth ahead, not the acquisition, is the open question. | Scenario Shortlist | 2026-11-20 | +3.9% | 2027-02-01 |
| SIMO | Silicon Motion Technology Corporation | memory | Borderline | Very cheap with real data center growth, but it borrowed about $1.13B to build inventory in a cyclical flash market; the same reasoning as Penguin. | Manual add, from Candidate files | 2026-11-25 | +8.9% | 2027-02-02 |
| TT | Trane Technologies plc | cooling | Borderline | Growth is moderate (17.7% in the latest quarter, 10.3% over the trailing year) with a backlog up 70%, but about 27x earnings already pays for part of it, margins are being squeezed by investment and weaker pricing, and the data-center share is not given; the price leaves less room than strong needs. | Composite top 30 | 2026-11-20 | +5.1% | 2027-02-04 |
| TWLO | Twilio Inc. | tools | Borderline | About 20% growth at a low price with net cash, but Q4 guidance points to slowing in its largest business, a real near-term weakening; the same reason Dynatrace is borderline. | Scenario Shortlist | 2026-11-20 | +7.9% | 2027-02-11 |
| VICR | Vicor Corporation | electrical | Borderline | At about 9.4x sales and 32x earnings (Valuation read) it is less cheap than it looked, those multiples rest partly on royalties that may not recur, and product growth is capped until the new fabs run from mid-2027. | Manual add, from Candidate files | 2026-11-25 | +4.6% | 2027-02-18 |
| AAOI | Applied Optoelectronics, Inc. | networking | Mixed | Very fast growth and a large order book at about 2.7x run-rate sales, but it cannot fund itself (FCF about -93%, about $1.8B of stock issued in four quarters, cash for under two quarters at current capex), in the optical links most exposed to a slowdown. | Manual add, from Candidate files | 2026-11-25 | +10.5% | 2027-02-25 |
| AMD | Advanced Micro Devices, Inc. | processors, racks, networking | Mixed | Data center revenue expected to more than double in 2027, but 15x sales after a 97% rise already pays for that doubling, with most of the growth exposed in a downturn and an unresolved short report. | Scenario Shortlist | 2026-11-20 | +0.0% | 2027-02-02 |
| AMKR | Amkor Technology, Inc. | wafers | Mixed | Large customer commitments ($3.2B of advances, about $3B of Nvidia agreements) at about 13x normal earnings, but total sales were flat in the latest quarter, the AI growth is small in the total and arrives as new capacity comes online, and capex leaves FCF negative until then. | Manual add, from Candidate files | 2026-11-25 | +7.2% | 2027-02-08 |
| AMZN | Amazon.com, Inc. | runtime, processors, data, tools, trust | Mixed | AWS growth is large and the price undemanding, but at company level growth is 12-15% because retail dominates, and capex exceeds operating cash. Unlike Microsoft, it is not funding the buildout from its own cash. | Composite top 30 | 2026-11-20 | +3.0% | 2027-02-04 |
| ARM | Arm Holdings plc American Depositary Shares | processors | Mixed | Neoverse cores in the agent-era server CPUs with data center royalties more than doubling, but about 31x sales and 184x earnings pay for data centers lifting the whole company for years while total growth is guided to 21%, and stock pay exceeds free cash flow. | Manual add, from Candidate files | 2026-11-25 | +6.2% | 2027-02-03 |
| ASX | ASE Technology Holding Co., Ltd. | wafers | Mixed | Leading-edge packaging expected to double at reasonable multiples, but FCF is -14% with the gap filled by debt, advanced packaging is a minority of sales, and the debt figures are unreliable enough that staying power cannot be judged. | Sub-sector Shortlist top 10 | 2026-11-20 | +19.3% | 2027-02-04 |
| AVPT | AvePoint, Inc. | trust, data | Mixed | Positioned for agent governance with ARR up 27%, but the stock is near its high after raised guidance, so recent progress is largely priced, and reported revenue growth is slowing. | Manual add, from Candidate files | 2026-11-20 | +7.5% | 2027-02-25 |
| BAND | Bandwidth Inc. | tools | Mixed | An owned voice network AI voice agents use, at about 1.6x sales, but revenue includes pass-through fees, the AI share is unknown, and Debt / OCF of 4.7 years against thin cash flow is close to weak. | Manual add, from Candidate files | 2026-11-20 | +11.9% | 2027-02-18 |
| BE | Bloom Energy Corporation | power | Mixed | On-site power with 110-138% growth and AI customers, but about 8.5x sales and 81x earnings already pay for much of it, margins rest on grid scarcity, and its cash record is short and weak. | Sub-sector Shortlist top 10 | 2026-11-20 | +14.4% | 2027-02-04 |
| CBRS | Cerebras Systems Inc. | processors, racks, runtime | Mixed | Fast inference demand with a $26.1B backlog and about 5-6x 2027 sales on guidance, but 79% of revenue is OpenAI and related customers, FCF is -184% of sales with under two years of runway at the current burn, and stock pay is 74% of sales; it depends on one lab's funding to fund itself. | Manual add, from Candidate files | 2026-11-25 | +5.1% | - |
| CDNS | Cadence Design Systems, Inc. | processors | Mixed | Every AI chip design needs its tools, with a 1.3-year backlog, strong cash and modest downside, but 12.8x sales and 56x earnings already pay for growth near 20% for many years. | Manual add, outside Candidate files | 2026-11-20 | +7.9% | 2027-02-16 |
| CRWD | CrowdStrike Holdings, Inc. | trust | Mixed | Steady mid-20s growth with record net new ARR, agent security products and strong cash, but about 36-39x sales leaves very little room, and the all-stock Zscaler deal adds dilution and non-organic revenue. | Manual add, from Candidate files | 2026-11-25 | +3.8% | 2027-03-02 |
| DDOG | Datadog, Inc. | trust | Mixed | Broad growth with agent demand ahead, but about 11x sales already pays for high-20s growth for years, and the large AI customer's cut shows how fragile part of the demand is. | Composite top 30 | 2026-11-20 | +5.3% | 2027-02-09 |
| DELL | Dell Technologies Inc. | racks, networking | Mixed | Large orders and backlog at low multiples, but the run rate is already near guidance, so much of the growth is recognized, and squeezed AI-server margins may keep it from reaching earnings. | Composite top 30 | 2026-11-20 | +14.0% | 2027-02-25 |
| ENTG | Entegris, Inc. | memory, wafers | Mixed | Materials consumed in every wafer, more resilient than equipment, with improving cash, but part of the jump is recovery from a weak year, and about 50x earnings after a 66% rise already pays for the acceleration continuing. | Manual add, from Candidate files | 2026-11-25 | +5.9% | 2027-02-09 |
| EXLS | ExlService Holdings, Inc. | data | Mixed | Accelerating data and AI services growth with steady cash, but part of the acceleration is bought with no organic figure, and a fair P/E near the stock's high leaves little unpriced. | Manual add, from Candidate files | 2026-11-20 | +9.7% | 2027-02-23 |
| FFIV | F5, Inc. | trust, runtime, tools | Mixed | Well placed for agents with strong finances, but growth is 10-13% and guided slower, and the price already pays for AI adoption not yet in revenue. | Composite top 30 | 2026-11-20 | +6.2% | 2027-01-26 |
| FORM | FormFactor, Inc. | wafers, memory | Mixed | Accelerating growth in AI chip and HBM testing with capacity being added, but gross margin is 10.5pp above its low and expected to normalize, its cash record is usually thin, and there is no backlog. | Sub-sector Shortlist top 10 | 2026-11-20 | +1.9% | 2027-02-03 |
| FROG | JFrog Ltd. | trust | Mixed | Growth tied directly to AI coding with strong reported cash, but about 16x sales after a 65% rise already pays for that driver for years, and stock pay of 25% of sales falls on shareholders as dilution. | Manual add, from Candidate files | 2026-11-20 | +10.4% | 2027-02-11 |
| FTNT | Fortinet, Inc. | trust | Mixed | Steady 20% growth, billings ahead of revenue and exceptional finances, but at about 11x sales and 40x earnings after a 56% rise the price already pays for the extra growth. | Composite top 30 | 2026-11-20 | +12.0% | 2027-02-04 |
| GLW | Corning Inc | networking | Mixed | Optical fiber growing 44% and lifting total growth to about 19% at fair multiples, but the total grows in the high teens because of a large slower base, the biggest optical leg is a 2028 story, and AI fiber sits in the links that slow most. | Manual add, from Candidate files | 2026-11-25 | +4.8% | 2027-01-27 |
| GTLB | GitLab Inc. | tools | Mixed | AI coding has become a tailwind and the price (about 5.6x sales, net cash) assumes growth keeps easing, but growth is still slowing (from about 29% to 21%), consumption is about 4% of sales, and stock pay exceeds free cash flow; unlike Atlassian, the slowdown is not a timing effect. | Manual add, from Candidate files | 2026-11-20 | +5.6% | 2026-12-01 |
| GWRE | Guidewire Software, Inc. | data, tools | Mixed | Core insurance systems moving to the cloud with AI acquisitions on top, but about 7.5x sales already pays for ARR growth near 19% continuing, and revenue growth slowed to about 15% in the latest quarter. | Manual add, from Candidate files | 2026-11-20 | +12.8% | 2026-12-03 |
| ICHR | Ichor Holdings, Ltd. | wafers | Mixed | A sharp pickup at about 0.7x sales, but reported earnings are barely above zero, so the low multiple mostly reflects thin margins, and it is not self-funding; two customers at 76% of sales is weighed against the price, and the price is low for a reason. | Manual add, from Candidate files | 2026-11-25 | +1.8% | 2027-02-08 |
| INTA | Intapp, Inc. | data, tools, trust | Mixed | AI products in the systems professional firms run on, but growth is mid-teens and about 5.3x sales without profits already gives credit to AI not yet in revenue; stock pay leaves FCF after SBC near 4%. | Manual add, from Candidate files | 2026-11-20 | +6.1% | 2027-02-02 |
| INTU | Intuit Inc. | data, tools | Mixed | Cheap, strong cash and a system agents must use, but growth is slowing and guidance was cut to 9-10%, and agents replacing its products rather than adding to their use is an open risk to the core. | Composite top 30 | 2026-11-20 | +0.6% | 2027-02-25 |
| IOT | Samsara Inc. | data, tools | Mixed | Steady 30% growth on proprietary operations data with net cash, but about 10x ARR already pays for years of that growth, and stock pay exceeds free cash flow. | Manual add, from Candidate files | 2026-11-20 | +7.0% | 2026-12-03 |
| KC | Kingsoft Cloud Holdings Limited | runtime | Mixed | Fast AI cloud growth at 1.2x sales, but a history of negative FCF, heavy stock issuance, losses, thin evidence and most growth at risk in a downturn. | Scenario Shortlist | 2026-11-20 | +22.3% | 2027-03-24 |
| KLAC | KLA Corporation | wafers, memory | Mixed | Growth mostly still ahead with a backlog into 2027, but at 9-10x run-rate sales the price is full for a cyclical equipment maker and holds only if wafer-fab spending continues; Lam and Applied are cheaper for similar exposure. Price decides it. | Composite top 30 | 2026-11-20 | +11.0% | 2027-02-04 |
| KLIC | Kulicke and Soffa Industries, Inc. | wafers, memory | Mixed | A sharp turn with a real AI packaging product at a low price, but much of the jump looks like a cyclical rebound against an easy comparison, with the AI part not split out and thin cash. | Sub-sector Shortlist top 10 | 2026-11-20 | +8.9% | 2027-02-04 |
| LITE | Lumentum Holdings Inc. | networking | Mixed | Lasers sold out through 2029 with guidance about 70% above trailing sales, but margins 27pp above their low rest on laser scarcity, it has issued heavy stock, and the pending Marvell deal sets its price. | Sub-sector Shortlist top 10 | 2026-11-20 | +11.7% | 2027-02-02 |
| LSCC | Lattice Semiconductor Corporation | processors | Mixed | Fast-rising server demand and strong cash, but about 12.6x run-rate sales already pays for the 2027 target, and reported growth is inflated by a recovery year and the AMI acquisition. | Sub-sector Shortlist top 10 | 2026-11-20 | +5.4% | 2027-02-09 |
| META | Meta Platforms, Inc. | data | Mixed | Fast ad growth at a low P/E, but the step-up is levelling off, the new products are unsized, and capex of about 43% of sales leaves FCF near zero after stock pay with $53B of new debt and falling margins. Unlike Alphabet, the growth is not accelerating. | Composite top 30 | 2026-11-20 | +12.1% | 2027-01-27 |
| MOD | Modine Manufacturing Company | cooling | Mixed | Sold-out data center cooling at about 2x sales, but it cannot fund the growth (FCF negative, Debt / OCF 6.4 years) and has had execution misses; the spinoff and merger change what the company will be. | Scenario Shortlist | 2026-11-20 | +13.0% | 2027-02-03 |
| MRVL | Marvell Technology, Inc. | processors, networking | Mixed | Large reported deals would put most growth ahead, but current growth is slowing, the Alphabet deal is unconfirmed and undercut by the reported TPU shift to MediaTek, and 11.5x sales assumes the re-acceleration. | Scenario Shortlist | 2026-11-20 | +14.9% | 2026-12-01 |
| MTSI | MACOM Technology Solutions Holdings, Inc. | networking | Mixed | Fast data center growth in 1.6T and 3.2T optical chips with a defense base and self-funding, but about 8.6x run-rate sales and 46x earnings already pay for that pace, in the links most exposed to a slowdown. | Manual add, from Candidate files | 2026-11-25 | +4.8% | 2027-02-04 |
| MYRG | MYR Group Inc. | electrical | Mixed | Data center and grid work with a record backlog and little at risk, but organic growth ahead looks moderate once acquisitions are set aside, 20x earnings is fair rather than low, and cash flow is thin. | Sub-sector Shortlist top 10 | 2026-11-20 | +9.6% | 2027-02-24 |
| NET | Cloudflare, Inc. | runtime, tools, trust | Mixed | Growth near 40% and rising with three routes into agent demand, but about 33-37x sales pays for many years at that pace, FCF after SBC is near -9%, and its net cash is borrowed. | Manual add, from Candidate files | 2026-11-25 | +4.8% | 2027-02-09 |
| NTAP | NetApp, Inc. | data | Mixed | Storage growth jumped to 30% with dependable cash, but the jump is flattered by a flat year-ago quarter, the AI part cannot be separated, and the 45% rise already recognizes much of it. | Manual add, from Candidate files | 2026-11-20 | +9.5% | 2026-12-01 |
| NTSK | Netskope, Inc. Class A Common Stock | trust | Mixed | About 30% growth with controls aimed at agents, but about 10.5x ARR near its high pays for much of it, ARR is growing more slowly than revenue, and the business is not self-funding (operating cash negative). | Manual add, from Candidate files | 2026-11-20 | +19.1% | 2026-12-02 |
| OKTA | Okta, Inc. | trust, tools | Mixed | Well placed for agent identity with strong cash and net cash, but growth is about 11% and easing, and about 10x sales after a 142% rise pays in advance for agent revenue that does not yet exist. | Sub-sector Shortlist top 10 | 2026-11-20 | +8.4% | 2026-12-01 |
| ONTO | Onto Innovation Inc. | wafers, memory | Mixed | Packaging and HBM orders into 2027 at a reasonable multiple, but the surge is recent and flattered by a weak comparison quarter, and $1.47B of new debt leaves Debt / OCF at 5.6 years. | Composite top 30 | 2026-11-20 | +4.9% | 2027-02-18 |
| PANW | Palo Alto Networks, Inc. | trust | Mixed | Fast security growth with AI demand and strong cash, but about 20x sales already pays for much of it, and part of the growth is bought through CyberArk with no organic figure. | Composite top 30 | 2026-11-20 | +6.8% | 2027-02-16 |
| PCOR | Procore Technologies, Inc. | data, tools | Mixed | Construction software with AI coworkers just launched and little at risk, but about 7.5x sales without profits pays for high-teens growth with little room, and new debt has moved it to net debt. | Manual add, from Candidate files | 2026-11-20 | +5.2% | 2027-02-11 |
| PDFS | PDF Solutions, Inc. | data, wafers | Mixed | Steady 20% growth in chip manufacturing data with an agentic product just launched, at a reasonable 5.4x sales, but growth is steady rather than rising, earnings are thin (P/E 87.5) and it is not self-funding (FCF after SBC near -11%). | Manual add, from Candidate files | 2026-11-25 | +5.6% | 2027-02-11 |
| PL | Planet Labs PBC | data | Mixed | Accelerating growth from a hard-to-reproduce archive backed by contracts, at a reasonable multiple, but the growth is mostly defense rather than AI and it is not self-funding (FCF after SBC near -10%, shares up 18% through stock sales). | Manual add, from Candidate files | 2026-11-20 | +6.4% | 2026-12-10 |
| PLTR | Palantir Technologies Inc. | data, tools, runtime | Mixed | Exceptional, accelerating growth with very strong cash and net cash, but 44x sales and 90x earnings pay for years of near-100% growth; even if sales doubled, EV/sales would still be above 20x. | Sub-sector Shortlist top 10 | 2026-11-20 | +20.0% | 2027-02-01 |
| PWR | Quanta Services, Inc. | electrical, power | Mixed | Backlog-supported grid growth with solid funding and a cushioned downside, but about 50x earnings already pays for years of the current pace, and part of the acceleration is acquired. | Composite top 30 | 2026-11-20 | +3.9% | 2027-02-18 |
| Q | Qnity Electronics, Inc. | wafers | Mixed | Materials consumed in every wafer with AI demand in both segments and consistent cash, but growth is holding near 20% rather than rising, about 41x earnings already pays for it, and it carries $2.9B of net debt from its spin-off. | Manual add, from Candidate files | 2026-11-25 | +2.4% | 2027-02-25 |
| RDVT | Red Violet, Inc. | data, trust, tools | Mixed | Steady 20% growth in identity data with strong cash and little at risk, but after a 95% rally about 9x run-rate sales and 62x earnings has moved ahead of the business. | Manual add, from Candidate files | 2026-11-20 | +3.9% | 2027-03-03 |
| S | SentinelOne, Inc. | trust | Mixed | Steady 21% growth with agent security products at a reasonable ARR multiple, but stock pay is more than eight times free cash flow (FCF after SBC about -26%), and the AI products have not lifted total growth; growth near 21% does not yet cover that cost. | Manual add, from Candidate files | 2026-11-20 | +10.4% | 2026-12-03 |
| SAP | SAP SE | tools, data | Mixed | Cloud growth and a system agents keep using, but total growth is low teens and 26x earnings already pays for the cloud migration, with the AI upside unproven and reaching customers slowly. | Composite top 30 | 2026-11-20 | +7.4% | 2027-01-28 |
| SBGSY | Schneider Electric S.E. | electrical, cooling | Mixed | Data center demand has more than doubled at a reasonable 3.4x sales, but it is diluted in a broad business growing about 8-12%, and the $22.6B PTC deal adds debt and industrial-software exposure that does not follow the buildout. | Scenario Shortlist | 2026-11-20 | -1.9% | 2027-02-18 |
| SEI | Solaris Energy Infrastructure, Inc. | power | Mixed | Very large contracted on-site power demand ($16B) growing over 100%, but margins are 32pp above their low, capex of about 175% of sales is funded with heavy borrowing, and after a 400% rise in two years much of the contracted growth looks priced. | Manual add, from Candidate files | 2026-11-25 | +5.8% | 2027-02-23 |
| SHOP | Shopify Inc. | tools, data | Mixed | Steady 30% growth from a checkout agents must reach, strong cash and little at risk, but 10.9x sales already pays for that growth continuing for years, with the agentic part unsized. | Sub-sector Shortlist top 10 | 2026-11-20 | +14.6% | 2027-02-10 |
| SMTC | Semtech Corporation | networking | Mixed | A data center line growing 158% toward a target above $1B, but the slower rest of the company holds total growth down, about 7.7x sales and 56x earnings already pay for part of the ramp, and coverage doubts the long-term targets. | Manual add, from Candidate files | 2026-11-25 | +4.8% | 2027-03-15 |
| SNDK | Sandisk Corporation | memory | Mixed | Huge growth with about $94B contracted at floor prices, but most of it is NAND pricing (gross margin 73pp above its low), price falls are forecast and the floor levels are unknown. | Composite top 30 | 2026-11-20 | +7.7% | 2027-02-04 |
| SNOW | Snowflake Inc. | data | Mixed | Rising growth on a platform agents need, but 16.6x sales without profits already pays for years of AI-driven consumption that cannot yet be measured, and stock pay leaves FCF after SBC near -8%. | Scenario Shortlist | 2026-11-20 | +8.4% | 2026-12-02 |
| SNPS | Synopsys, Inc. | processors | Mixed | Essential design tools and IP with named AI deals and modest downside, but most of the reported 42-46% growth is the Ansys acquisition, organic growth is likely low-to-mid teens, about 8.8x sales pays for much of it, and the deal added about $10B of debt. | Manual add, outside Candidate files | 2026-11-20 | +6.0% | 2026-12-08 |
| SPXC | SPX Technologies, Inc. | cooling | Mixed | Cooling towers grow with data centers at a fair price after a 46% fall, but HVAC margins are compressing with EBITDA guidance cut, part of the growth is bought, and the data-center share is unknown. | Sub-sector Shortlist top 10 | 2026-11-20 | +6.5% | 2027-02-23 |
| TEM | Tempus AI, Inc. | data | Mixed | A hard-to-copy clinical data library with licensing growing, but it has never funded itself, debt now exceeds cash after heavy borrowing, and growth has slowed to about 23%. | Manual add, from Candidate files | 2026-11-20 | +3.5% | 2027-02-23 |
| TOST | Toast, Inc. | data, tools | Mixed | Steady 21% growth with strong cash, net cash and little at risk, at about 30x earnings, which is fair rather than expensive. Held back because growth is easing from about 25% and the inputs show nothing that would re-accelerate it; with accelerating growth it would be a strong case. | Manual add, from Candidate files | 2026-11-20 | +10.3% | 2027-02-11 |
| UCTT | Ultra Clean Holdings, Inc. | wafers | Mixed | A sharp pickup at about 0.7x sales, but earnings are close to zero so the low multiple mostly reflects thin margins, operating cash is negative and covered with new borrowing, and the latest quarter is flattered by a weak comparison. | Manual add, from Candidate files | 2026-11-25 | +3.1% | 2027-02-23 |
| VECO | Veeco Instruments Inc. | wafers | Mixed | Management expects a 2027 acceleration at a low multiple, but little AI growth is visible yet (the trailing year grew 6.6%), earnings are thin, and the pending all-stock Axcelis merger ties its price to Axcelis. | Manual add, from Candidate files | 2026-11-25 | +5.4% | 2027-02-24 |
| VEEV | Veeva Systems Inc. | data, tools | Mixed | High-quality and resilient with exceptional cash, but growth ahead is steady mid-teens and 10.4x sales already pays for it; the AI upside is not visible. | Composite top 30 | 2026-11-20 | +2.0% | 2026-12-03 |
| WAY | Waystar Holding Corp. | data, tools | Mixed | Revenue-cycle software moving to agents with strong cash, but part of the growth is bought through Iodine (organic may be mid-teens), Debt / OCF is 4.7 years, and a possible sale may already be in the price. | Manual add, from Candidate files | 2026-11-20 | +5.4% | 2027-02-16 |
| WDC | Western Digital Corporation | memory | Mixed | Hard drive demand from cloud providers lifting growth above 40% with about 30% FCF and net cash, but gross margin is 30pp above its low on a drive shortage, Toshiba is adding supply, and unlike Seagate the inputs show no supply agreements to cushion pricing. | Manual add, from Candidate files | 2026-11-25 | +7.2% | 2027-02-04 |
| YOU | Clear Secure, Inc. | trust, tools | Mixed | Accelerating 28% growth with about 43% FCF and net cash, but about 30x earnings already pays for the acceleration, and its business verifies people rather than agents, so the AI link is a question of fit, not just thin coverage. | Manual add, from Candidate files | 2026-11-20 | +6.3% | 2027-02-24 |
| ZETA | Zeta Global Holdings Corp. | data | Mixed | Organic growth near 30% at a modest multiple, but about 16 points of reported growth are acquired, margins are above their low, FCF after SBC is about 3.6%, and the 69% rise already reflects much of the progress. | Scenario Shortlist | 2026-11-20 | +13.2% | 2027-02-23 |
| ZS | Zscaler, Inc. | trust | Mixed | Steady 25% growth with AI bookings building, but ARR growth is guided to slow to about 17%, stock pay exceeds FCF, and the price is now set by CrowdStrike's all-stock deal rather than its own business. | Composite top 30 | 2026-11-25 | +3.7% | 2027-02-25 |
| AGYS | Agilysys, Inc. | data, tools | Thin | Subscription-led growth in the mid-to-high teens is firming, cash is solid and there is no downside risk. But the AI role is inference only, and at about 8x sales and 70x earnings the price already pays for the non-AI growth to continue for many years. Little identifiable growth is left beyond what is priced. | Manual add, from Candidate files | 2026-11-20 | +9.1% | 2027-01-25 |
| APPF | AppFolio Inc. | data, tools | Thin | Growth near 20% is steady, cash is strong and essentially none of its demand is at risk, but none of it comes from AI. The reads show little path for AI beyond existing APIs. Main problem: the price (42.5x earnings) already pays for the existing growth, leaving little ahead. | Manual add, from Candidate files | 2026-11-20 | +6.0% | 2027-02-04 |
| AR | Antero Resources Corporation | power | Thin | It is cheap, self-funded and has little downside. But there is little AI growth that can be identified, since the link to data centers runs only through gas prices. Current growth is pricing and hedging, and margins are well above normal. | Sub-sector Shortlist top 10 | 2026-11-20 | +4.9% | 2027-02-10 |
| ATEN | A10 Networks, Inc. | runtime, trust | Thin | Small enough that AI demand could move it, with steady cash and net cash. But the acceleration comes from one non-AI segment, and the price (45.6x earnings after an 80% rise) pays for more than the reads support. | Scenario Shortlist | 2026-11-20 | +6.7% | 2027-02-03 |
| BRZE | Braze, Inc. | data | Thin | Steady growth near the high 20s, but Salesforce's agreed cash acquisition at $47.50 caps the upside, and the stock trades just below it; the same reason Varonis is thin. | Manual add, outside Candidate files | 2026-11-20 | +0.5% | 2026-12-08 |
| CEG | Constellation Energy Corporation | power | Thin | It holds long hyperscaler nuclear contracts at modest multiples. Main problem: AI-driven volume growth is modest (uprates are about 7% of capacity plus Crane), reported growth leans on Calpine and pricing, and margins are 22pp above their low. FCF is thin and debt is 4x OCF. | Composite top 30 | 2026-11-20 | +0.3% | 2027-02-23 |
| DUOL | Duolingo, Inc. | data | Thin | It is cheap (3.9x), has strong cash and little downside, and user growth is up 23%. However, revenue growth slowed to 13.7% from about 40%, with AI framed mainly as a threat. Main problem: little growth ahead, and AI may substitute for the product. | Manual add, outside Candidate files | 2026-11-20 | +7.1% | 2027-02-25 |
| ENB | Enbridge Inc. | power | Thin | Stable contracted gas assets with a C$38B secured backlog, but no AI growth can be identified and EBITDA grows in the low single digits. About 22x earnings is a full price for that. Main problem: little growth ahead plus heavy leverage (Debt/OCF 9.3 years) and reliance on new debt and stock. | Sub-sector Shortlist top 10 | 2026-11-20 | +2.9% | 2027-02-12 |
| EPD | Enterprise Products Partners L.P. | power | Thin | Steady volume growth, a low valuation and dependable cash. But there is no identifiable AI growth (no data-center contracts), growth is commodity- and production-driven, and FCF is declining. | Composite top 30 | 2026-11-20 | +1.2% | 2027-02-02 |
| FICO | Fair Isaac Corporation | data, tools | Thin | Its credit scores are entrenched, cash is very strong and the price is low after a 60% fall. Main problem: no AI growth path is shown, and current growth rests on mortgage-score pricing that regulators are challenging. Buybacks were funded with debt. | Sub-sector Shortlist top 10 | 2026-11-20 | +2.1% | 2027-01-27 |
| FRSH | Freshworks Inc. | tools | Thin | Cheap, with strong and improving FCF and net cash. But growth is easing to about 14-15% and AI is an add-on with no revenue shown. The low P/E is likely flattered by a one-off item. | Manual add, from Candidate files | 2026-11-20 | +7.3% | 2027-02-09 |
| HUBS | HubSpot, Inc. | tools | Thin | Agent-reachable CRM, cheap, with net cash. But growth is falling toward about 12%, net revenue retention is 102%, and customers' AI shift is already slowing purchases. None of the AI potential shows as growth. | Scenario Shortlist | 2026-11-20 | +7.0% | 2027-02-10 |
| KGS | Kodiak Gas Services, Inc. | power | Thin | It has a foothold in on-site gas power (one 76 MW contract with a hyperscaler-backed customer) at a reasonable P/E. Main problem: AI growth cannot be sized (79% of sales is compression), FCF is negative, the dividend strains cash and debt is heavy at 5.1 years of OCF. | Manual add, from Candidate files | 2026-11-25 | +2.8% | 2027-02-24 |
| KNTK | Kinetik Holdings Inc. | power | Thin | Record gas volumes, solid FCF and little downside. But no AI-driven growth can be identified, and the price mostly reflects the Targa takeover talk. Payouts exceed FCF and Debt / OCF is 5.5 years. | Manual add, from Candidate files | 2026-11-25 | +9.3% | 2027-02-24 |
| LSEGY | London Stock Exchange Group plc | data | Thin | Its data cannot be reproduced and cash generation is strong, with little downside. But growth is high single digits, AI revenue is unsized, and at about 34x earnings the price already pays fully for the steady growth. | Composite top 30 | 2026-11-20 | +10.4% | 2027-03-04 |
| NLST | Netlist, Inc. | memory | Thin | Settlement licensing gives high-margin income. But the growth is legal income, the step-up has largely happened already, and the AI products cannot be sized. Product sales are falling, a patent ruling went against it, and a 560% rise already prices the licensing it has won. | Manual add, from Candidate files | 2026-11-25 | +2.2% | 2027-03-02 |
| NRG | NRG Energy, Inc. | power | Thin | The Texas data-center project and retail base mean little current demand at risk, at 15x earnings. Main problem: little AI growth within two years. The project's EBITDA is set for 2032, 2027 EBITDA is seen flat, and margins are 13.8pp above their low with very heavy debt (Debt/OCF 10.7 years). | Manual add, from Candidate files | 2026-11-25 | +2.1% | 2027-02-23 |
| NTNX | Nutanix, Inc. | runtime | Thin | Strong cash generation, net cash and little downside. But growth ahead is mid-teens and driven by storage, and management sees AI as long-term. The low P/E is flattered by a one-off item. | Scenario Shortlist | 2026-11-20 | -14.2% | 2027-02-24 |
| OKE | ONEOK, Inc. | power | Thin | It is cheap, holds fee-based assets and has little downside. Main problem: no AI-driven growth can be identified, since reported growth comes from acquisitions and commodities. Leverage is high (4.8 years of OCF) and FCF is narrowing. | Sub-sector Shortlist top 10 | 2026-11-20 | +4.0% | 2027-02-22 |
| ORA | Ormat Technologies, Inc. | power | Thin | Geothermal has a Google link and an enhanced geothermal pipeline that is further out. But its own 2028 target is only 2-6% above trailing sales, at about 39x earnings the price already pays for the upside, and FCF is negative and funded with debt, with near-term maturities. | Manual add, from Candidate files | 2026-11-25 | +0.5% | 2027-02-24 |
| QLYS | Qualys, Inc. | trust | Thin | It is very profitable and resilient. But growth is steady near 10% with billings slowing to 8%, no AI revenue is visible, and at about 30x earnings the price already pays for AI hope the reads do not support. | Composite top 30 | 2026-11-20 | +11.0% | 2027-02-04 |
| RELX | RELX Plc | data, trust | Thin | Proprietary data keeps its value and little is at risk, but growth is about 2–7% with no AI revenue. The price is fair for that pace and AI may threaten its Legal and STM businesses. Main problem: little growth ahead. | Composite top 30 | 2026-11-20 | +5.7% | 2027-02-11 |
| SMCI | Super Micro Computer, Inc. | racks, cooling | Thin | AI server growth is huge and it is very cheap at 3.9x earnings. But the problems clearly outweigh this. A DOJ smuggling probe, export curbs and investigations, on top of its accounting history, go to whether it can keep operating as it has. It burns cash and needs outside funding, has unreconciled financing items and gets 44% of revenue from one customer. | Scenario Shortlist | 2026-11-20 | +9.7% | 2027-02-02 |
| TLN | Talen Energy Corporation | power | Thin | The Amazon nuclear contract ($18B) and PJM capacity are real, and contracts cushion it. Main problem: little volume growth comes in the near term, margins are 18.5pp above their low, which the price relies on, and debt is very heavy at 12.4 years of OCF. | Manual add, from Candidate files | 2026-11-25 | +2.3% | 2027-02-25 |
| TRGP | Targa Resources Corp. | power | Thin | Record Permian volumes, self-funded capex and little downside. But no identifiable AI growth, trailing growth of only 4%, a price near its high (P/E 25), and payouts above FCF on rising debt. | Manual add, from Candidate files | 2026-11-25 | -1.7% | 2027-02-18 |
| TRP | TC Energy Corporation | power | Thin | Dependable regulated cash and some pipeline expansions approved on AI power demand. But growth ahead is modest relative to its size, the price pays for income rather than growth, and Debt / OCF is 8.1 years with the dividend absorbing FCF. | Manual add, from Candidate files | 2026-11-25 | +0.8% | 2027-02-12 |
| TTAN | ServiceTitan, Inc. | data, tools | Thin | It is a field-service platform that agents could act in, growing about 21%. Main problem: Max AI revenue is arriving slowly, revenue-recognition timing raises doubts about the figures, and law firms are investigating. FCF after stock pay is about -10%, and the full 6.5x sales already pays for current growth. | Manual add, from Candidate files | 2026-11-20 | +2.9% | 2026-12-03 |
| VRNS | Varonis Systems, Inc. | trust | Thin | Its data access controls extended to AI are well positioned, with growth up to about 17%. Main problem: Proofpoint's cash deal at $49.75, with the stock trading near it, caps the upside. On its own figures the price is full and FCF after stock pay is about 1%. | Manual add, from Candidate files | 2026-11-20 | +0.8% | 2027-02-08 |
| VST | Vistra Corp. | power | Thin | Long-term hyperscaler power deals at low multiples with modest volume risk. Main problem: little volume growth ahead, and the growth rests on pricing with margins 30pp above their low. The Texas hookup pause and thin FCF add to it. | Composite top 30 | 2026-11-20 | +6.4% | 2027-02-25 |
| WES | Western Midstream Partners, LP | power | Thin | Record throughput, dependable cash and a modest price with a high yield. But there is no AI link in the inputs, growth is partly acquired, and distributions take nearly all operating cash, so growth is funded with debt and new units. | Manual add, from Candidate files | 2026-11-25 | +1.3% | 2027-02-17 |
