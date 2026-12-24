# Watchlist Discovery — Working Notes

## Objective
A repeatable process that builds the watchlist from the screener, and finds new AI companies on each run.

## Approach
- Each piece is its own piece of infrastructure, with its own deliverable.
- Each piece should be explainable on its own.
- We design and settle each piece in order, before moving to the next.
- Current holdings are out of scope.

## Design decisions
- Each step gets source material, not the previous step's conclusions. Conclusions are saved for review and training.
- The AI search runs for every company. Physical filing searches stay tied to each company's sub-sectors; any digital sub-sector runs all digital searches.
- The confirmed AI companies are the universe the later stages narrow; they do not add to it.
- A read describes a company; it does not judge it. Later steps can read earlier reads.
- Growth has two lenses, independent and allowed to overlap. They are separated by the kind of reasoning, not by time: current growth is based on evidence, and potential growth is extrapolation. They are not mutually exclusive, because counting only growth beyond what a company already captures dropped companies such as MU. They are not nested, because that would bring the evidence back into potential growth.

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

## Next stages (agreed, not built)
1. **Watchlist:** the high growth AI companies. Price and financials do not decide entry. Some companies have pending acquisitions; check for these before adding a company.
2. **Prioritization:** does the growth justify the financials and the price right now? Sets the deep-dive order.
3. **Deep dive:** the full analysis.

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
- Pending deals: handle by hand once step 15 writes its list, checking each deal's status first. Signed deals can still fail, so these companies are judged like any other. From the first run's potential growth reads (searched for deal language; a read that words its deal differently could be missed):
  - Being bought: BRZE (Salesforce), CCC (taken private by a GTCR group), VRNS (Proofpoint; shareholder vote 22 December 2026), ZS (CrowdStrike, all-stock), CART (DoorDash), TXNM (Blackstone Infrastructure), LITE (Marvell, all-stock), MOD (Samsung).
  - Merging: VECO (with Axcelis, all-stock), SHLS (with ARRAY; no terms in the sources), D (with NextEra).
  - Unclear: RRC (the read says EQT "has agreed to, or proposed to" acquire it).
- Graphs: `AI Sub-Sectors.md` names knowledge graphs only among companies that make data usable. Consider saying in the Data section that a holder whose data is already structured as a graph (e.g., Red Violet's identity graph) is closer to what models and agents can use.
- Applications: no sub-sector in `AI Sub-Sectors.md` covers companies whose product is an AI application (e.g., SoundHound). Decide whether to add one.
- Data centers: no sub-sector covers companies that build and lease AI data centers. In the step 8 run, two were kept with no sub-sector. Decide whether to add one.
- Market screen: step 1 let in TCPA, a TransCanada PipeLines security that duplicates its parent, TC Energy (TRP), and whose FMP data stops in 2022. It was removed from `confirmed_ai_companies.csv` by hand. Exclude such securities in the screen before the next run.
- Step 5's revenue tables can show the filing's internal unit codes (for example `UREF_…`) in place of the currency. The numbers are right; the label comes from the XBRL unit ID.
