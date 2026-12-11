# Watchlist Discovery — Working Notes

**Status: still being worked out. Nothing here is final, and nothing has been built.**

## Objective
A repeatable process, run monthly or quarterly, that builds the watchlist from the screener: every real AI company with real growth, at a cost we can sustain. The deep dives are chosen from it.

## Agreed so far
- **Universe:** the screener (`large_actives_with_metrics.py`). No change.
- **The two gates:** real growth and real AI fit.
  - Valuation never excludes a company.
- **Growth floor:** 10%, on either trailing-year or latest-quarter sales growth.
  - Either measure, so companies just starting to accelerate aren't cut.
  - About 970 of about 1,730 screener companies pass.
  - Only RELX on today's watchlist fails.
- **AI fit is judged fresh.** The old A/B tiers are not used: they came from descriptions alone.
- **Consistent reads:** every company gets the same reads, with the same inputs.
- **Shortlist 1 Steps 1–4 become the description step,** run one sub-sector at a time.
  - **Keep:**
    - staging (industries plus description searches);
    - judging fit by what the company does, not by matched terms;
    - inferring the AI role of digital companies;
    - scripts that check the model's output.
  - **Drop:** the tiers, the ranking, the 100-company cap, and Steps 5–6.
- **From Shortlists 2 and 3:**
  - Keep a review pass on key judgments ("don't anchor").
  - Keep one entry per company across sub-sectors.
  - Use pass/fail gates, not large rankings or top-N cutoffs.
  - Everything else retires.
- **Current holdings** are out of scope.

## Proposed design (under discussion)
1. **Discovery builds the watchlist:**
   - the screener;
   - the growth floor (a script);
   - the description step, which gives each company its first sub-sectors;
   - the fetch (figures, news filtered for AI by script, the filings set);
   - AI Role, which decides fit and confirms or changes the sub-sectors, with a review pass.

   Every company that passes is on the watchlist: one list, probably 250 to 300 companies.
2. **Each watchlist company has three reads,** AI Role, Current growth and Potential growth, plus the screener's strength and price figures, refreshed free with each screener run.
3. **Prioritization picks the deep dives** from those reads and figures.
   - Growth counts most.
   - When growth looks similar, strength and price decide. This is Shortlist 1's rule, applied to the screener figures.
4. **The deep dive** does the full analysis, including financial status and valuation.

**Proposed, not yet agreed:** retire Financial status, Valuation and the Overall case as watchlist reads, since the deep dive does that work. `Prioritization Prompt.md` would then read Potential growth plus the figures instead of the Overall case.

## Inputs per read
- **AI Role:**
  - description (FMP profile);
  - revenue by segment (FMP segment data; complete for about 73% of companies);
  - News AI (three months of FMP news, filtered for AI);
  - sub-sectors (from the description step);
  - `AI Sub-Sectors.md`;
  - the filings file.
- **Current growth:**
  - the four growth figures;
  - gross margin vs its 5-year low;
  - revenue by segment;
  - a slice of the statements instead of the full statements (about 24,000 tokens): 12 quarters of sales, about 10 years of annual gross margin, and 8 quarters of acquisition spending.
  - No filings.
- **Potential growth:**
  - the AI Role read (with its sub-sectors) and the Current growth read;
  - trailing sales and market cap;
  - the Upside sections of `AI Sub-Sectors.md`;
  - the filings file.

## Filings file
One script and one file per company, with every search run for every company.
- **Business and segments:** for AI Role.
- **The company's sub-sector searches:** for AI Role.
- **AI exposure (new):** for AI Role. AI revenue, customers, workloads and run rate, written from scratch with tight terms, so no two-sentence gate.
- **Shortage, pricing and backlog:** for Potential growth (contracted revenue, design wins, pricing).
- **AI investments:** for Potential growth (capacity, production ramps, AI acquisitions). Narrow it to cut generic capex noise.
- **Not used:** customer concentration and customer deposits (downside and cash items), physical AI, management commentary, AI's effect on the financials (apart from the AI revenue terms), growth drivers and outlook, and headwinds.
- **If Financial status is retired,** the separate full version for the watchlist is no longer needed.

## Open
- Whether to retire Financial status, Valuation and the Overall case (see above).
- How Prioritization weighs Potential growth against the strength and price figures.
- Watchlist size, and how often the reads are refreshed.
- Monthly or quarterly runs.

## Next steps
1. Settle the open items.
2. Write the AI exposure terms and narrow the AI investments terms. Test them on a few companies.
3. Draft the description-step prompt from Shortlist 1.
4. List what changes in the existing prompts and scripts: News AI filtering, the Current growth slice, the filings searches, Prioritization's inputs, and adding companies in the merge.
