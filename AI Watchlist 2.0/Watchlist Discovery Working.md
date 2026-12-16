# Watchlist Discovery — Working Notes

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

## Before the full run (in order)
1. Top priority: AI description pass saves its picks only once, after reading every chunk (277 companies for networking). Decide whether it should write as it goes, like the read and judge do.
2. AI role read batch size: the 8-company test used about 220k tokens. Test one heavy batch of 15, or lower `BATCH_SIZE` to 10.
3. Finish `AI Watchlist README.md` step by step, then its opening map; delete `Working README.md`. Update it for any changes from items 1 and 2.
4. Clean-up review: remove test files and outdated files so only the real step 1 output remains in `output/`.
5. Push to main only when the user says so.

## Part 1: Potential AI companies, steps 1 to 4 (built: see `Working README.md`)
AI market screen, AI sub-sector keyword match, AI description pass, potential AI companies.

## Part 2: Confirmed AI companies, steps 5 to 9 (built: see `Working README.md`)
Objective (agreed): narrow the potential AI companies to the companies with a credible path to meaningfully benefit from the growth of their sub-sectors, and give the growth step the context it needs to judge them.
Steps (agreed):
5. AI role sources (script): for each company in `potential_ai_companies.csv`, its filing passages, revenue breakdown and news in one source file.
6. AI role read (prompt, in batches): each session reads all of `AI Sub-Sectors.md` as context, then writes each company's AI Role read from its description and source file. No keep or drop, no sub-sector labels, and no earlier labels or reasons.
7. AI role judge batches (script): checks every read, writes `ai_role_judge_batches.md` and `ai_role_reads_all.md` for reference.
8. AI role judge (prompt): assigns each company's sub-sectors from its read, without the description pass's labels, and decides whether it has a credible path to meaningfully benefit. Its file, with reasons, is saved.
9. Confirmed AI companies (script): checks every judgment, writes `confirmed_ai_companies.csv` (each kept company with the judge's sub-sectors, no reasons) for the growth step, and `ai_role_judged_all.md` for reference.

Decided:
- Each step gets source material, not the previous step's conclusions. Conclusions are saved for training.
- The AI search runs for every company. Physical filing searches stay tied to each company's sub-sectors; any digital sub-sector runs all digital searches.
- Step 5 is built and tested: `ai_role_sources.py --potential [sub-sectors]`, about 11 seconds a company. Filings older than two years count as none.
- Step 6 is built and tested: `AI Role Read Prompt.md`. Each session costs about 100k tokens of setup plus about 10k per company.
- Step 7 is built and tested: `ai_role_judge_batches.py`.
- Step 8 is built and tested: `AI Role Judge Prompt.md`, on 8 companies (6 kept, 2 dropped as expected). About 96k tokens a session.
- Step 9 is built and tested: `confirmed_ai_companies.py`.
- Judge objective: keep the companies with a real, meaningful role in AI, today or on a credible path to one, and place each in the sub-sectors where that role sits.
- Judge question: based on its AI Role read, does it have a meaningful role in the AI sub-sectors today, or a credible path to meaningfully benefit from their growth, and in which sub-sectors? Meaningful means large enough to matter to the company as a whole.
- Judge criteria (agreed):
  1. Both ways count: supplying the sub-sectors, or building and running AI itself (its own models, AI products, or data that powers them).
  2. Using AI is not a role: a company that buys AI tools to cut its own costs is a customer. It counts only if AI is part of what it sells, or its data and models are a product.
  3. No evidence means drop: no AI role and no capabilities that fit a sub-sector, in the filings, the news or background knowledge.
  4. Size against the whole company: share of revenue where the figures show it reliably; otherwise the company's size and what it sells, invests in and plans. The larger the company, the larger an AI business must be to matter. A small line in a large company isn't meaningful today, though it may have a path.
  5. A path rests on the read, not on activity alone: AI work under way, or capabilities that closely fit a sub-sector (data, technology, customers, distribution). No AI activity at all counts against it at this stage, so keep only where the fit is close. "Exploring AI" isn't a path.
  6. Evidence exists but size is unclear: keep, and say so.
  7. Place it in each sub-sector where the meaningful role or path sits, using the company descriptions in `AI Sub-Sectors.md`; leave out sub-sectors it only touches in passing.
  8. A meaningful role that fits no sub-sector is kept, with no sub-sector and a line saying what the role is.
  9. Don't judge how much the company will grow.
- Judge output: one file per company, `8_ai_role_judge/{SYMBOL}_ai_role_judge.md`, saved after each decision: Sub-sectors (names as in `potential_ai_companies.csv`, or none), Decision (keep or drop), Reason (two to four sentences). Kept separate from the read file.
- Judge runs: batches of 30 from `ai_role_judge_batches.md`, decided and saved in groups of 10, reading each company's read file directly.

## After the AI Role (agreed, not built)
1. **Growth:** one read covering growth now and ahead, with a filter. The bar is strict: strong growth ahead, driven by AI. Run Steps 1 to 4, check the count, and tighten the bar if the list is over about 100.
   - Input, to decide first: the growth step's gather script builds one file per company from `confirmed_ai_companies.csv`, and writes its batches. Open: what goes in it. The current growth figures and the AI Role read (as context) at least; possibly more filing searches, and the news in full or with more added.
2. **Watchlist:** the companies that pass growth. Price and financials do not decide entry.
3. **Prioritization:** does the growth justify the financials and the price right now? Sets the deep-dive order.
4. **Deep dive:** the full analysis.

## To do: deep dive search changes (agreed, not yet made)
From what this session's AI Role tests showed. The searches are in `AI Data Extraction Prompt.md`.
1. Cut the company names TSMC, Amkor and Arm-based. At TSM, "TSMC" alone pulled in 11,358 of 15,676 words.
2. DDR term: `\b(LP)?DDR\d\b` becomes `\b(LP)?DDR\dX?\b`, to catch LPDDR5X.
3. AEC term: `\bAEC\b` becomes `\bAECs?\b`, to catch the plural.
4. Trust: add "AI security" and "securing AI". They recovered CrowdStrike's core AI role.
5. Runtime: drop "model" and "software" from the agent patterns (insurance, sales and transfer agents, "business model"); cut `sandbox` and `harness.{0,40}(agent|model)`.
6. Trust: drop "model" from the governance and observability patterns ("governance model").
- Optional, untested: hybrid bonding, hard disk drives and HDDs, active electrical cables, retimers, NPUs, FPGAs, WebMCP, universal commerce protocol, model or inference routing, solar, batteries.
- Keep in the deep dive: product names, shortage, pricing, backlog, buildout and permit terms, intellectual property and AI patterns, ungated broad terms. The deep dive's questions need them, and its review step removes the excess.
- Beyond searches: the deep dive's data summary could use the filings' revenue tags (segment and product revenue with growth), and its tags could show each passage's period.

## To address once the infrastructure is built
- Graphs: `AI Sub-Sectors.md` names knowledge graphs only among companies that make data usable. Consider saying in the Data section that a holder whose data is already structured as a graph (e.g., Red Violet's identity graph) is closer to what models and agents can use.
- Applications: no sub-sector in `AI Sub-Sectors.md` covers companies whose product is an AI application (e.g., SoundHound). Decide whether to add one.
