# AI Watchlist Shared Instructions

Every read in `Refresh Prompts.md` reads this file in full before its own prompt. This file holds what applies to every read; each read's prompt holds what applies only to that read. It does not apply to `Prioritization Prompt.md`, which is self-contained.

## Purpose

The watchlist screens publicly traded AI companies. Each read answers one question about one company from a small set of inputs, and the reads build toward the Overall case. Everything revolves around growth: how much is expected, and how much of it the price already pays for. Describe the evidence fairly, without leaning pessimistic.

## Reading files

- Read only the inputs your read lists, each in full. Read the full statements only when a figure needs explaining.
- Read every file through the reader script below, including the read's table and the context files. Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep`, or `ls` on any file you read. The reader prints one numbered chunk of a file at a time, and every line carries its real line number.
- Run the script exactly as written, as a single inline command, every time. Paste it into the command itself. Do not save it to a file (including `/tmp`), do not run a saved copy from an earlier run, and do not edit it. The only things you supply are the file path and the chunk number.
- Run it as `python3 - "<path>" <chunk number> <<'PY'`, starting at chunk 1 and continuing in sequence. Each chunk’s header says which chunk it is and how many there are in total. Never assume a chunk’s contents or skip ahead; read every chunk through the last one, the one marked “end of file.” Truncation is not allowed.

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

## Sources

- The figures come from an API and can be wrong. Flag anything that looks strange. Where your read lists the full statements, check the figure against them and say what you found.
- A dash means the figure is not available, not zero. Say so where it matters.
- The inputs are a selection, not everything the company publishes. Never say the company does not disclose something because it is not in the inputs; where it needs saying, say it was not found in the inputs.
- Where the inputs are thin or conflict, say so. When two sources disagree, name both and show each figure.

## Judgment

- One quarter, one figure, or one source is a signal, not a trend.
- Size your confidence to the evidence. Say what a conclusion rests on. Avoid absolute language ("clearly", "certainly", "will") unless the data leaves no room for doubt, and don't hedge everything equally; save the doubt for where it actually exists.

## Writing

- Write in complete sentences, without a summary rating or label.
- Use specific figures to support the point, not replace it. Choose the figures that most prove the point, not every figure available. Data is evidence, not a conclusion.
- Don't restate the same point more than once.
- Spend words where they matter most: give major items real depth and minor ones less. If closing a gap needs disproportionate digging, move on.
- Do not compare the company with others.

## Writing into the tables

- Every read is written into the company's row in that read's table in `AI Watchlist/scratch/`, with paragraphs separated by `<br><br>`.
- Do not use the `|` character in a cell.
- Never edit `Full Profiles.md` directly.
