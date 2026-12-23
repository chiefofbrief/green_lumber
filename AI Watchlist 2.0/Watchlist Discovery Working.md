# Watchlist Discovery — Working Notes

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

## Status
- Parts 1 and 2 (steps 1 to 9) are built and tested. `AI Watchlist README.md` describes every step.
- Steps 1 to 9 have been run: `ai_market_screen.csv`, 985 companies; 639 matched in step 2; `potential_ai_companies.csv`, 360 companies; `confirmed_ai_companies.csv`, 330 companies, then 329 after TCPA was removed by hand (see To address).
- Steps 10 and 11 (current growth) are built and tested on 7 companies, and step 12 (potential growth sources) on 10. None has been run in full. `AI Watchlist README.md` describes them.
- Next: write the potential growth read prompt (step 13), then run steps 10 to 13.

## Design decisions (Parts 1 and 2)
- Each step gets source material, not the previous step's conclusions. Conclusions are saved for review and training.
- The AI search runs for every company. Physical filing searches stay tied to each company's sub-sectors; any digital sub-sector runs all digital searches.
- The confirmed AI companies are the universe the later stages narrow; they do not add to it.
- A read describes a company; it does not judge it. Later steps can read earlier reads.

## What the tests showed
- AI description pass: memory (86 companies, 8 chunks) took about 126k tokens, saving after each chunk.
- AI role read: a batch of 15 heavy chip and networking companies finished cleanly. Sessions compact after about 8 heavy companies (about 410k tokens of context). After compaction, the session reread the prompt and `AI Sub-Sectors.md` in full before continuing, as `.claude/rules/compaction.md` and the prompts' rule require, with no drop in quality.
- AI role judge: 8 companies took about 106k tokens. Keep and drop calls held across two runs; two companies gained a sub-sector on the second.
- Current growth read: 7 companies took about 110k tokens. With 4 quarters, the reads back-calculated earlier quarters' growth, and couldn't time acquisitions against sales. With 8 quarters of sales, acquisitions and financing, they tied each deal to its quarter's sales jump and debt.

## Rules files (Claude Code), worth exploring further
- A Markdown file in `.claude/rules/` holds standing instructions for every Claude Code session in the repository. Without a `paths:` setting at its top (an "unscoped rule"), it is loaded like `CLAUDE.md` and, per Claude Code's docs, reloaded from disk after every compaction, so it survives where a prompt's own text gets summarized away.
- First use: `.claude/rules/compaction.md` tells any session following a prompt file to reread that prompt and its documents after compaction. In the read retest the session did exactly that. The same rule is also in each prompt, so which one triggered it is not known.
- Not yet confirmed: that it reloads in the user's own sessions (the test ran as a subagent), and what else it suits. Try other standing rules in a later session.
- In the step 6 run, four agents compacted. Only one reread before doing anything else; the other three wrote or read a little first, then reread everything and corrected their reads. The rule is followed, but not strictly in order.

## Orchestrator sessions
- The harness gives the orchestrator session's starting message to every agent it starts, even general-purpose ones. In the step 3 run, the agents saw company names from that message.
- So an orchestrator's starting message must hold nothing that could steer a judgment: no company names, no expected results. Ask for those checks in a later message, after the agents have finished.
- Every orchestrator's starting message tells it to have each agent read the prompt with the Reader Script, with the script and the exact command in the agent's launch message. At the end, it reports for each batch any file read without the Reader Script and any other departure from the prompt, and reruns nothing until we decide.
- Every orchestrator message spells out, word for word and in its own code block, the exact message the orchestrator sends each agent, with an instruction to copy and paste it unchanged except for the batch number.

## After Part 2 (agreed, not built)
There are 329 confirmed AI companies, so growth has to do most of the narrowing.
1. **Current growth:** built as steps 10 and 11. The script gathers, from FMP: sales, growth, acceleration and gross margin for 8 quarters and 5 fiscal years plus TTM; acquisitions; free cash flow, net cash and shares; and the step 5 revenue breakdown, with a legend giving every formula. The read describes the sales trajectory, what's driving it and how it's financed, without judging.
2. **Potential growth:** its own steps, after current growth.
   - Step 12, built, gathers each company's size (sales TTM, market cap), investment figures (capex, D&A and R&D, annual and quarterly) and three filing searches: contracted demand, AI investments and customer concentration.
   - Step 13, the read, works from the AI role read, the current growth read, `AI Sub-Sectors.md` and the step 12 file.
   - Left out:
     - pricing terms, because in recent filings they mostly match tariffs and input costs;
     - deferred revenue, because its level reflects how a company bills, the cases that matter show in the contracted demand passages, and it suits financial status better;
     - guidance and growth-driver searches.
   - The read must not treat investment as growth, R&D levels as good in themselves, or risk-factor wording as fact.
   - It narrows the field. How strict it is gets decided after seeing its results.
3. **Watchlist:** the companies that pass growth. Price and financials do not decide entry. Some companies have pending acquisitions; check for these before adding a company.
4. **Prioritization:** does the growth justify the financials and the price right now? Sets the deep-dive order.
5. **Deep dive:** the full analysis.

## Potential growth judge, step 15 (in design)
Agreed so far:
- **Structure:** like Part 2. Step 14 (script, built and tested) checks every potential growth read and writes judge batches of 30. Step 15 is the judge (prompt). Step 16 (script) writes the kept list; its name and output file still need a name that fits the tier frame.
- **Tiers:** the screen; a meaningful AI role; high growth potential. Step 15 decides the third. Whether it is called a watchlist, and how valuation and financial status come in after it, is not decided.
- **Objective:** decide which confirmed AI companies have high potential for sales growth from AI. Keep those and drop the rest. The kept companies form the next tier.
- **Question (verbatim):** does the company have high potential for sales growth from AI?
- **Input:** the potential growth read only.
- **Not judged:** valuation and financial status.
- **Strictness:** not eliminating companies for the sake of it, and not keeping everything. How strict it is gets decided after seeing its results.
- **High (verbatim):** High means the AI growth still ahead of the company is large enough to drastically increase its total sales.
  - No numbers, and no wording about the company's size: total sales brings size in already, and naming it could tilt the judge toward small companies.
  - Edge cases, such as AI leading modest growth or a fast AI segment inside a large group, go in the criteria or Common mistakes, and only if a test shows they're needed.
- **`AI Sub-Sectors.md`:** not read by the judge. The read already turns it into company-specific analysis, and the full file invites judging the sub-sector instead of the company, and favouring companies it names. A rule tells the judge to take the read's account of the landscape as given. The step 15 test runs the same batch of 30 with and without the file and compares decisions and reasons.
- **Batch size:** 30. Drift risk is low (a batch of reads is about 32K tokens). The larger risk is judging each company against the others in its batch, since batches are sorted by industry; it goes in Common mistakes. The step 15 test checks a full batch of 30, first ten against last ten.
- **Test (30 hand-picked companies, run with and without `AI Sub-Sectors.md`):** the two runs agreed on 29 of 30; with the file, the judge framed reasons by sub-sector and kept one close call (U) the other dropped. The prompt runs as written, without the file. The calls followed the bar: AMZN and SO dropped as AI growth large in dollars but small against total sales; SKHY dropped as growth resting on shortage pricing.
  - To watch in the full run: comparing companies within an industry batch (the test list was mixed), and how strict it is (18 of 30 kept, on a list weighted toward well-known AI names).
- **Potential:** not defined in the prompt. The reads already keep to the evidence (checked in the step 13 test), and a definition of how certain the growth must be would push the judge toward keeping more.
- **Guidance to place as the prompt is written:** size (judge the growth a company would add, not its size); growth already showing against growth still ahead; growth that may not last; thin reads; the line with financial status.

The prompt is being written in `Potential Growth Judge Prompt.md`, one approved piece at a time.

## Part 3 redesign: two growth lenses (in design)
The step 15 run kept companies whose AI growth is already visible and quantified, through backlog, contracts or targets, and dropped those whose growth has not shown yet. Part 3 asked one growth question, potential, and fed it the current growth evidence, so the evidence crowded out the extrapolation. The step 15 output is kept for comparison.
- **Objective:** from the confirmed AI companies, find those where AI could drive strong sales growth, either through growth that is under way now or coming in the near term, or through potential that has not shown yet. Later steps order them for deep dives by valuation and financial status.
- **Two lenses, independent and allowed to overlap.** They are separated by the kind of reasoning, not by time: current growth is based on evidence, and potential growth is extrapolation. They are not mutually exclusive, because counting only growth beyond what a company already captures dropped companies such as MU. They are not nested, because that would bring the evidence back into potential growth.
- **Current growth question (verbatim):** Is AI driving substantial sales growth at the company now or in the near term, and can that growth last?
  - Whether it can last covers funding, temporary margins and customer concentration.
- **Potential growth question (verbatim):** Could AI drastically increase the company's sales?
  - No time limit. It extrapolates from the company's position and what it is doing, and leaves out downsides.
- **Combining:** a company that clears both lenses is, all else equal, the most interesting. Whether clearing either one is enough to pass is not decided; it could let most physical companies through.
- **Order of work:** the redesign starts at step 10: current growth sources, read and a new judge; then potential growth sources, read and judge; then combining.
- **Old outputs during the redesign:** the old reads and judge outputs (steps 11, 13, 14 and 15) are kept in `output/archive_first_run/` for comparison with the new ones, above all the potential growth judge's before and after. Old script outputs are deleted before each rerun, since there is nothing to compare. Delete the archive once the pipeline is final.
- **Potential growth read test, things to check:** whether the reads drift into downsides (funding, competition, customer concentration, the economy), and whether they are overly optimistic. If either shows, add a common mistake for it.

## To do: deep dive search changes (agreed, not yet made)
Also in `AI Deep Dive/Deep Dive Working.md`. Do these after the watchlist work is finished.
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
- Pending deals: handle by hand once step 16 writes its list, checking each deal's status first. Signed deals can still fail, so these companies are judged like any other. From the step 13 reads (searched for deal language; a read that words its deal differently could be missed):
  - Being bought: BRZE (Salesforce), CCC (taken private by a GTCR group), VRNS (Proofpoint; shareholder vote 22 December 2026), ZS (CrowdStrike, all-stock), CART (DoorDash), TXNM (Blackstone Infrastructure), LITE (Marvell, all-stock), MOD (Samsung).
  - Merging: VECO (with Axcelis, all-stock), SHLS (with ARRAY; no terms in the sources), D (with NextEra).
  - Unclear: RRC (the read says EQT "has agreed to, or proposed to" acquire it).
- Graphs: `AI Sub-Sectors.md` names knowledge graphs only among companies that make data usable. Consider saying in the Data section that a holder whose data is already structured as a graph (e.g., Red Violet's identity graph) is closer to what models and agents can use.
- Applications: no sub-sector in `AI Sub-Sectors.md` covers companies whose product is an AI application (e.g., SoundHound). Decide whether to add one.
- Data centers: no sub-sector covers companies that build and lease AI data centers. In the step 8 run, two were kept with no sub-sector. Decide whether to add one.
- Market screen: step 1 let in TCPA, a TransCanada PipeLines security that duplicates its parent, TC Energy (TRP), and whose FMP data stops in 2022. It was removed from `confirmed_ai_companies.csv` by hand. Exclude such securities in the screen before the next run.
- Step 5's revenue tables can show the filing's internal unit codes (for example `UREF_…`) in place of the currency. The numbers are right; the label comes from the XBRL unit ID.
