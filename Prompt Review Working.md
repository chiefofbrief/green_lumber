# Prompt Review Working

Comparing `AI Watchlist/Refresh Prompts.md` with `AI Deep Dive/Deep Dive Prompts.md`. Edits are made only once the review is finished. Delete this file when done.

## Scope and approach

- **Files compared:** watchlist: `Refresh Prompts.md` and `Prioritization Prompt.md`; deep dive: `Deep Dive Prompts.md` and `AI Deep Dive Shared Instructions.md`.
- **Topic by topic,** not line by line: AI role, current growth, potential growth, downside, financial status, valuation, the verdict, and the rules that apply throughout. For each topic: what the best guidance is, and whether each workflow has it.
- **Anything can change,** including the watchlist's filing searches, the figures its scripts compute and the inputs each read gets. The question is whether a change is worth it and feasible.
- **Feasible for the watchlist** means cheap across 20 to 50 companies: numbers from the statements, data already in the inputs, or a narrow new search tested first. Not transcripts or long reading.
- **Same idea, same wording,** unless the data differs.
- **Rework whole bullets or sections,** covering both sides, never a sentence spliced in.

## Self-checks, answered at the end of every message

1. **Reread:** did I reread in full every file this message relies on?
2. **Scope:** did I stay within what was asked, edit nothing that wasn't approved, and offer anything else as a suggestion?
3. **Feasibility:** can every watchlist proposal be done cheaply with its data, or with a named change worth making? Did I rule anything out only because it would need a change?
4. **Whole units:** is every proposal a full draft of the reworked bullet or section, with both sides where there are two?
5. **Consistency:** where both workflows make the same point, did I propose one wording, or give the reason they differ?
6. **Value:** does every change add clarity, accuracy or a missing check, rather than rewording or cutting for its own sake?
7. **Status:** did I say clearly what is done, what is saved, what is on main and what is next?

Each answer ends with the edits this message would need to pass any check it fails.

## Agreed, to make once the review is done

1. **Watchlist, Current growth: where the growth comes from.** After the paragraph on revenue by segment, add:
   > Where the full statements show that part of the growth comes from an acquisition, or from an easy comparison with a weak period a year earlier, say so.

   Potential growth's rules already say these points belong in the read, but only Current growth has the statements to check them.

2. **Watchlist, the five-year low in gross margin.** In Current growth, Financial status and Valuation, after "treat a large gap as a possible sign, not proof", add:
   > The full statements, which go back about ten years, show whether that year was unusually weak.

3. **Watchlist, the growth mistake, worded as in the deep dive.** In Current growth, Potential growth and Overall case, replace the slowdown mistake with:
   > - Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.

   It also goes in `Prioritization Prompt.md` (item 11).

4. **Watchlist, Valuation: the news.** Replace "and News Sentiment shows why" with:
   > and News Sentiment gives the market's explanation, which is not necessarily the cause.

5. **Watchlist, AI Role: sub-sectors from what the company sells.** Replace "Start from the current sub-sectors, then add, drop or keep each based on the description and the news." with:
   > Start from the current sub-sectors, then add, drop or keep each based on what the company sells, as the description, the filing passages and the news show it, not on how often it mentions AI.

6. **Watchlist, AI Role: businesses outside AI.** Add to the AI Role bullet:
   > Where the inputs show businesses outside AI, say what they are and how large they are.

7. **Watchlist, AI Role: a Common mistakes section.**
   > ### Common mistakes to avoid
   > - Taking Revenue by segment as the whole business when it is marked incomplete. The note says what share of total revenue the listed segments cover; say so, and do not treat the missing part as zero.
   > - Giving a minor sub-sector as much weight as a major one. Weight each sub-sector by how much of the business it is; a minor one gets a brief mention.

8. **Watchlist, Current growth: two rules.**
   - Add: "The figures come from an API and can be wrong. Flag anything that looks strange, check it against the full statements, and say what you found."
   - Change the interpretation rule to: "Interpreting what the figures show together is wanted, such as whether a speed-up is recent; one quarter is a signal, not a trend."

9. **Watchlist, Potential growth: management's guidance.** Add News AI to Potential growth's inputs (a change to the build step in `watchlist_refresh.py`), and add to the backlog paragraph:
   > Where News AI or the filing passages report management's guidance, say what it is and over what period.

   Not adding the deep dive's "taking timelines and growth claims at face value" mistake: the watchlist leans toward potential growth, and the deep dive is where it gets tested.

10. **Watchlist, Potential growth: backlog.** "whether it can be cancelled" becomes "whether it can be cancelled or delayed".

11. **Same idea, same wording.**
    - The kind-of-business multiple: use the watchlist Valuation wording ("Judging a multiple without regard to the kind of business. Software usually trades at higher multiples than hardware or construction, so a multiple that is high for one can be ordinary for the other.") in Valuation, the Prioritization prompt, and the deep dive's Valuation considerations.
    - The growth mistake (item 3) also goes in the Prioritization prompt.

12. **CapEx/D&A in the watchlist.** The numbers script computes it as a new column for Financial status, and the prompt gets the deep dive's guidance word for word. Settle the exact placement in the Financial status piece.

13. **Deep dive, Wrap-up: Considerations and Common mistakes.** Replace the wrap-up's Considerations section with:
    > ### Considerations
    > - Read the earlier answers together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several answers, but it is one concern.
    > - Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the answers suggest; or growth not yet visible that the answers give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.
    > - The market's view can feed back into the business. Where the price has fallen far or stayed low, or the press is harsh, look for signs that raising money has become harder or costlier, or that the company has changed its plans: investment delayed, or shares sold at a low price. Where the price has run up, look for the opposite: shares sold or acquisitions paid for in stock while the price is high. This matters most for a company that relies on outside money to fund its growth.
    >
    > ### Common mistakes to avoid
    > - Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
    > - Treating thin coverage as evidence against. The answers draw on three months of news, which covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information; judge it on growth, price and staying power.
    > - Holding concentration against a company. A small company growing fast usually depends on one product or a few customers; that is how it grows. It is a risk the price should compensate for, not a reason to hold it back.
    > - Marking a company down for stock pay alone. Stock pay is a real cost to set against the growth; it decides the verdict only when it overwhelms free cash flow and the growth does not cover it.
    > - Marking a company down for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
    > - Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.
    > - Taking the timelines and growth claims you read at face value. New technology attracts optimism, and companies, news, and analysts tend to run ahead of what has actually been built. Treat them as optimistic until the numbers back them.

    Only guards against what could skew the verdict; the earlier sessions already apply the guidance on reading figures. The deep dive's AI role and Growth sessions use a shorter thin-coverage wording: align them with this one in pieces 4 and 5.

14. **Watchlist, Overall case: Considerations and Common mistakes.**
    - Remove the paragraph "Read the three together, not as a checklist. …" from the body.
    - After Output, add a Considerations section:
      > ### Considerations
      > - Read Potential growth, Valuation and Financial status together, not as a checklist. None is a filter on its own, and weakness in one can be outweighed by strength in the others, but without meaningful growth still ahead there is no case. Count each concern once: a margin far above history, for example, may appear in several reads, but it is one concern.
      > - Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.
    - In Common mistakes to avoid: replace the slowdown mistake (item 3), and add at the end, word for word from Potential growth:
      > - Assuming the upside in the digital sub-sectors comes later than in the physical sub-sectors. It may come quickly or slowly; do not mark a company down on that assumption.

## Decided against

- **A demand-side downside read in the watchlist.** Deliberately left out so the watchlist does not lean pessimistic; its downside rests on financial status and valuation. Could be reconsidered later.
- **The "timelines and growth claims" mistake in the watchlist.** See item 9.

## Pieces still to do, in order

Each piece compares one read with its counterpart and covers only the differences that add real value. Shared wording is worth aligning because the deep dive is the later framing, but it's not essential where both already work the same way.

1. **Done (items 13 and 14).** Overall case and the deep dive wrap-up. A full Considerations and Common mistakes section for the verdict, built from the deep dive's own AI role, Growth, Financial status and Valuation prompts, plus what only the watchlist has, copied word for word, and the Prioritization bullet on two kinds of growth.
2. **Financial status and Financial status.** What the deep dive's figures and guidance would add to a lightweight check, so the watchlist doesn't let in or keep out companies wrongly; CapEx/D&A with the deep dive's guidance word for word (item 12); the customer-deposits search test.
3. **Valuation and Valuation,** including the margins point: the same core in both, presented as a consideration in the deep dive and as a step in the watchlist.
4. **Growth and Current growth plus Potential growth.**
5. **AI role and AI Role.**
6. **Whether the watchlist needs its own shared instructions,** decided last, once the pieces show what's common to every read.
