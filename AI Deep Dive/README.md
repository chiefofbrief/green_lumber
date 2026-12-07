# AI Deep Dive

An in-depth analysis of one company's stock: whether it can deliver a return over the next one to two years through its position in AI.

## Files
- `AI Deep Dive Shared Instructions.md`: what every session reads first: its role, the rules, how the answers are written, and the reader script
- `Deep Dive Prompts.md`: the five session prompts, in the order they run
- `Stock Data Fetch Prompt.md`: fetches the company's data by running `profile.py`, `numbers.py`, `analyst.py`, `news.py`, `management.py`, `earnings_calls.py` and `sec_filings.py`, then combines their reports into the data summary
- `AI Data Extraction Prompt.md`: builds the company's AI extracts from its 10-K, 10-Q, earnings calls, news and profile, with three scripts written into the prompt: one that runs the searches and stages the passages, a reader script, and one that applies the removals
- `scripts/deep_dive_setup.py`: creates the output file with every header
