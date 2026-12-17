# AI Description Pass Prompt

**AI description pass** asks one question about each company: is it positioned to meaningfully benefit from the growth of the `{SUBSECTOR}` sub-sector, based on the products and services it offers or could reasonably offer? Meaningful means the benefit could become a major driver of the company's growth.

The companies come from a script that gathered every company that might benefit from the sub-sector's growth, from its industry or from words in its description. You answer the question for each company, and keep the ones where the answer is yes, each with a reason.

## Inputs
- **The sub-sector:** one of `networking`, `power`, `electrical`, `wafers`, `cooling`, `data`, `trust`, `runtime`, `processors`, `racks`, `memory`, `tools`. If none is given, ask for one before starting. It is `{SUBSECTOR}` in the rest of this prompt.
- **`AI Sub-Sectors.md`:** describes each AI sub-sector: what it is, the companies in it, and its upside and downsides. Its `{SUBSECTOR}` section, which you read through the **`Section Script`**, explains what the sub-sector is and what drives its growth. Its Companies list gives examples, not a boundary.
- **`ai_keyword_match_{SUBSECTOR}.md`:** the companies to judge, one entry each, grouped by industry so similar companies sit together. Each entry is the company's description, beginning with a tag in square brackets: symbol, company name, industry, and the search terms its description matched, e.g. `[ANET | Arista Networks, Inc. | Computer Hardware | Networking equipment and protocols: networking; ethernet; switching]`. A company gathered for its industry alone is tagged `no match`. The script only gathered the companies; it did not judge them.

## Reading files
- Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
- Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
- Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
- Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
- Never assume a chunk's contents or skip ahead.

The one exception is `AI Sub-Sectors.md`, which you read through the **`Section Script`** in step 1.

## Steps

### 1. Read the sub-sector
Run the **`Section Script`** (at the end of this prompt) as a single inline command, with the sub-sector as the argument: `python3 - {SUBSECTOR} <<'PY'`

It prints the `{SUBSECTOR}` section of `AI Sub-Sectors.md`. Read all of it closely. Use it to judge whether each company is positioned to benefit from the sub-sector's growth. Its Companies list gives examples, not a boundary.

### 2. Start the picks file
Run this command exactly as written, with `{SUBSECTOR}` filled in. It creates the folder if needed and `ai_description_picks_{SUBSECTOR}.md` empty, or empties one left by an earlier session:
`mkdir -p "AI Watchlist 2.0/output/part1_potential_ai_companies/3_description_pass" && : > "AI Watchlist 2.0/output/part1_potential_ai_companies/3_description_pass/ai_description_picks_{SUBSECTOR}.md"`

### 3. Read the companies and decide, one chunk at a time
Read `ai_keyword_match_{SUBSECTOR}.md` in full with the **`Reader Script`** (at the end of this prompt), run as:
`python3 - "AI Watchlist 2.0/output/part1_potential_ai_companies/2_keyword_match/ai_keyword_match_{SUBSECTOR}.md" <chunk number> <<'PY'`
- After chunk 1, say how many chunks there are, and report your progress after every ten chunks.

For each company in the chunk, answer the question: is it positioned to meaningfully benefit from the growth of the `{SUBSECTOR}` sub-sector, based on the products and services it offers or could reasonably offer?

When you finish a chunk, save the companies you kept from it with the **`Append Command`** (at the end of this prompt), one line each as described in the **Output** section. Then read the next chunk. If you kept none from a chunk, skip the command.

## Output
- **`ai_description_picks_{SUBSECTOR}.md`:** one company per line, as `SYMBOL:reason`, with the symbol exactly as in its tag, each company once. The file contains the list and nothing else.
- **Each reason:** one or two complete sentences that stand on their own. Say what the company offers, or could reasonably offer, how that positions it to benefit from the growth of `{SUBSECTOR}`, and, where you can tell, how much that might matter to the company.
- **In your reply:** the number of chunks you read, the number of companies in `ai_keyword_match_{SUBSECTOR}.md`, and the number you kept.

## Common mistakes to avoid
- **Asking whether a company belongs to the sub-sector instead of whether it benefits from the sub-sector's growth.** A company does not have to make what the sub-sector makes. A direct supplier to it also benefits: one whose equipment, materials, components, testing, manufacturing or installation go into what the sub-sector makes or builds. A loose or indirect link is not enough.
- **Leaving a company out because it fits another sub-sector better.** A company can be kept in several sub-sectors.
- **Judging by whether the description mentions AI.** Judge the business. Descriptions often say nothing about AI, especially for digital companies. A vertical software company whose customers' work runs inside its system holds data that models lack, even if its description never mentions AI.
- **Relying on the description alone.** Descriptions can leave out a company's main businesses or be out of date. Check each company against what you know about it.
- **Misjudging "meaningfully".** Judge it by whether the company has the capabilities to make the benefit that large. If you can't tell, keep it.
- **Judging by the matched terms.** The terms in the tag are hints only. A company tagged `no match` can be positioned to benefit, and a company with many matches may not be.
- **Judging the later chunks less carefully than the early ones.**

## Rules
- Judge each company from its description and what you know about it. Label any point from your own knowledge '(background knowledge)' in the reason.
- Use only the files this prompt names. Do not look anything up.
- If your context has been compacted, reread this prompt, `AI Watchlist 2.0/AI Description Pass Prompt.md`, in full, then every document it tells you to read, before doing anything else.
- Never alter `AI Sub-Sectors.md` or `ai_keyword_match_{SUBSECTOR}.md`. `ai_description_picks_{SUBSECTOR}.md` is the only file you write, and only with the command in step 2 and the **`Append Command`**. Do not write process notes or commentary into it.
- Run every command from the repository root. Run the **`Section Script`** the same way as the **`Reader Script`**: exactly as written, without removing the other sub-sectors from its table. The only thing you supply is the sub-sector.

## Section Script
```bash
python3 - {SUBSECTOR} <<'PY'
import sys
NAMES = {"processors": "Processors", "wafers": "Wafers and advanced packaging", "memory": "Memory",
         "networking": "Networking", "cooling": "Cooling", "racks": "Racks and servers", "power": "Power",
         "electrical": "Electrical equipment", "data": "Data", "tools": "Tools", "trust": "Trust",
         "runtime": "Runtime"}
lines = open("AI Sub-Sectors.md", encoding="utf-8").read().split("\n")
out = []
for line in lines[lines.index("### " + NAMES[sys.argv[1]]):]:
    if out and (line.startswith(("## ", "### ")) or line == "#### How the downsides apply"):
        break
    out.append(line)
print("\n".join(out))
PY
```

## Reader Script
```bash
python3 - "<path>" <chunk number> <<'PY'
import sys

path, n = sys.argv[1], int(sys.argv[2])
LIMIT = 20000
lines = open(path, encoding="utf-8", errors="ignore").read().split("\n")
chunks, cur, size = [], [], 0
for i, line in enumerate(lines, 1):
    s = f"{i}: {line}"
    if cur and size + len(s) + 1 > LIMIT:
        chunks.append(cur)
        cur, size = [], 0
    cur.append(s)
    size += len(s) + 1
if cur:
    chunks.append(cur)
total = len(chunks)
if n < 1 or n > total:
    print(f"No chunk {n}. This file has {total} chunks.")
    sys.exit()
print(f"=== chunk {n} of {total} ===")
print("\n".join(chunks[n - 1]))
if n == total:
    print("=== end of file ===")
PY
```

## Append Command
```bash
cat >> "AI Watchlist 2.0/output/part1_potential_ai_companies/3_description_pass/ai_description_picks_{SUBSECTOR}.md" <<'EOF'
SYMBOL:reason
SYMBOL:reason
EOF
```
Run it as a single inline command, with `{SUBSECTOR}` filled in and the example lines replaced by one `SYMBOL:reason` line for each company you kept from the chunk. Keep `<<'EOF'` and the closing `EOF` exactly as shown. This command only adds lines to the end of the picks file; it is not a way to read files.
