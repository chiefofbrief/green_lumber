# Tiering

## Purpose
Every company stays on the watchlist (`data/screener/AI Watchlist (working).md`). Tiering decides which companies to prioritize for a closer look: a short list of strong companies, out of which the top 5-10 get a full deep dive. It works from each company's **Overall case** (`data/screener/Overall Case/`), which weighs the four reads (Potential growth, Valuation, Financial status, Pessimistic).

## Steps
1. **Sort.** Place every company in strong, mixed or thin, judged on its own Overall case. Run as four parallel agents, each given about a quarter of the companies in random order, using the prompt below. Each agent may read a company's four underlying reads, saved one file per company outside the repository for the run.
2. **Review.** Review every mixed company one at a time, in batches of 10, against its Overall case and sort reason, and decide whether it stays mixed or moves to strong. Thin companies are not reviewed: a thin company's Overall case shows little growth ahead or problems that outweigh it, so it would not reach strong.
3. **Short list.** Strong companies after the review form the short list, which is looked at manually. The top 5-10 are chosen from it for deep dives.

Results go in `Tiering.md`: the sort group and reason, then the review group and reason. A mixed company the review was genuinely torn on is marked **mixed (borderline)**, to revisit before the short list is final.

## Review principles
These were settled during the first review and apply to the sort and the review alike:
- **Judge the level of growth before its change.** Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. A slowdown matters in proportion to where growth ends up.
- **Thin coverage is missing information, not evidence against.** The news inputs cover large companies far more than small ones. For a lower-profile company, no AI story in three months of news means little; judge it on growth, price and staying power.
- **Concentration is weighed against the price, not held against the company.** A small company growing fast usually depends on one product or a few customers; that is how it grows. It is a risk the price should compensate for, not a reason to hold it back.
- **Stock pay and acquisitions do not exclude a company on their own.** Stock pay is a real cost to set against the growth; it decides a call only when it overwhelms free cash flow and the growth does not cover it. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- **What can rule a company out** is a price that already pays for many years of its growth, too little growth ahead, or a real staying-power problem (it cannot fund itself and depends on outside money it may not get).
- **Check unverified news that decides a call.** Where a single news item drives a company's group (a probe, a deal, a premium), verify it before relying on it.

## Sorting prompt
The prompt to use for future runs is below. The first run (recorded in `Tiering.md`) used an earlier version, whose paragraph on timing ("Growth that the reads place still ahead counts as growth ahead... In the digital sub-sectors the upside may come quickly or slowly...") and strong definition this version replaces. Tested on 16 companies, this version gave the same groups as the earlier one for 15 of them.

```
You are sorting companies on an AI-stock watchlist into three groups. Read the file [GROUP FILE]. Each company in it has its "Overall case" read: the case for prioritizing it as a candidate for a deep dive, the case against, and what it hinges on.

How to judge. Everything revolves around growth. The growth still ahead carries the most weight; the price, the company's staying power (whether it can fund that growth itself) and its downside (what is at risk if the AI buildout slows) are the context for that growth. None of them is a filter on its own.

What to look for: growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.

Price. Judge whether the price leaves room against the growth the reads support, and against what is normal for that kind of business. Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other. A price that already pays for many years of strong growth is still a real problem.

Staying power. The further off the growth is, the more it matters that the company can fund itself until it arrives.

The groups:
- strong: meaningful growth still ahead, visible or well grounded, that the price does not already fully believe in, and nothing in the read seriously undercuts it. The price leaves room for that growth, the company can sustain itself until the growth arrives, and the downside does not overwhelm it.
- mixed: a real case for growth ahead, with at least one real problem that could undercut it, such as a price that already pays for much of the growth, dependence on outside money, or much of the demand at risk in a downturn.
- thin: little growth still ahead, or the problems clearly outweigh the case.

Judge each company on its own read. Do not compare companies with each other, and do not aim for any number in each group.

You may read a company's four underlying reads (Potential growth, Valuation, Financial status, Pessimistic) in [LOOKUP FOLDER]/[SYMBOL].md whenever that would help your judgment. Do not edit any files.

Return a table with columns: Symbol, Group, Reason, Looked up. The reason says why the company is in its group, reflecting both sides of the read; for mixed and thin companies, it names the main problem. Include every company in the file.
```
