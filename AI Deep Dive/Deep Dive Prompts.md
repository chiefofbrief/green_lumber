# AI Deep Dive Prompts

The prompts for a deep dive, one per session, in the order they run. `README.md` says how to run them. Every session reads `AI Deep Dive/AI Deep Dive Shared Instructions.md` in full before its prompt.

---

## AI role

Read `AI Deep Dive/AI Deep Dive Shared Instructions.md` in full first, through the reader script it contains. Then answer question 1 for {TICKER} and write the answer into the output file, `{OUTPUT_FILE}`.

### Question

1. What does the company do, and what is its role in AI?
   - What does it make or sell, and who buys it?
   - What does it do in AI, and which sub-sectors in `AI Sub-Sectors.md` does that place it in? If none fit, say so.
   - How significant a player is it in those sub-sectors, and what gives it an edge there that would be hard to copy, such as low costs, scarce IP, real distribution, or a strong brand?
   - How much of the business is AI, and is AI core to its products and growth or an add-on? If not disclosed, say so.
   - What are its businesses outside AI, how large are they, and what drives their demand?

### Context

Required, each read in full through the reader script in `AI Deep Dive/AI Deep Dive Shared Instructions.md`:
- `AI Sub-Sectors.md` — The AI sub-sectors: what each covers and the kinds of companies in it, where its growth is, and what could hold it back. Use it to place the company in its sub-sectors. It is context, not data about the company.
- `data/companies/{TICKER}/{TICKER}_ai_extracts.md` — Verbatim passages from the company’s 10-K, 10-Q, earnings calls, news, and profile, selected for what they say about AI, growth, risks, investment, and funding. Each passage is one line that begins with a tag in square brackets naming its source file. Passages can start or end mid-sentence. This is a selection, not the full documents.
- `data/companies/{TICKER}/{TICKER}_data_summary.md` — The company’s fetched data: profile, numbers (sales growth and acceleration, key metrics, valuation and 24-month price, detailed annual and quarterly financials), analyst ratings, news, management and insider trading, an earnings call index, and a filings report. It does not contain the full earnings call transcripts or filing texts.

### Output

The output file already has a header for question 1. Write the answer under it. When you finish, commit and push the output file.

### Common mistakes to avoid
- Treating thin coverage as evidence against. For a lower-profile company, no AI story in the news is missing information.
- Taking a news story about another company for this one. The news can include stories about other companies with a similar name or the same ticker.
- Taking the segment table in the data summary as complete when it is marked incomplete. Take the full segment breakdown from the 10-K and 10-Q passages in the extracts.
- Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.
