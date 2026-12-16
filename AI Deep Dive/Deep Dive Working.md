# Deep Dive — Working Notes

## To do: search changes (agreed, not yet made)
Do these after the watchlist work (`AI Watchlist 2.0/`) is finished.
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
