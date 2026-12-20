# Potential Growth Judge Prompt

**Potential growth judge** asks one question about each company: does it have high potential for sales growth from AI? High means the AI growth still ahead of the company is large enough to drastically increase its total sales.

Each potential growth read describes a company without judging it: its AI growth opportunity, the growth it's capturing now, and the growth still ahead. You decide from the read whether the company has high potential, and keep it or drop it. Later steps assess the kept companies' valuation and financial status, so you do not.

## Inputs
- **`potential_growth_judge_batches.md`:** the companies to judge, one line per batch of up to 30, e.g. `Batch 3: ANET, CSCO, ...`. A finished batch ends with ` — done`. Do the first batch not marked done. If you were given a batch number, do that batch instead, even if it is marked done.
- **`{SYMBOL}_potential_growth_read.md`:** one file per company, starting with `# SYMBOL: Company Name`, in three sections:
  - **Its AI growth opportunity:** how much AI growth could reach the company, given the sub-sectors it is in and where it sits in them.
  - **The growth it's capturing now:** how much of its AI growth opportunity the company is already capturing in its sales.
  - **The growth still ahead:** how much of its AI growth opportunity is still ahead of the company, beyond what it is already capturing.

  Each read cites its evidence. Points from the writer's own knowledge are labeled "(background knowledge)".
