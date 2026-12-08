## Prioritization

**Prioritization** asks one question: which companies on the watchlist are worth a deep dive right now, and in what order?

### What makes a company worth a deep dive
Look for growth ahead that the price does not already believe in. That can come two ways: growth already visible in sales, backlog or orders that the price assumes will fade sooner than the reads suggest; or growth not yet visible that the reads give good grounds for, such as a position demand has to pass through, proprietary data or models, or early adoption, and that the price gives little credit for. Weigh both the same way: by how strong the grounds are and how much of the growth the price already pays for. Neither counts more for being visible or for being early, and do not assume growth that is not yet visible arrives later.

A company is worth a deep dive when that gap is already visible, or when it rests on a question a deep dive can answer: what the company does in AI, what management projects, or financial status that is questionable rather than bad. A deep dive cannot change a price that already pays for the growth, or settle a question only time will answer.

### Inputs
- `AI Watchlist/Full Profiles.md`: each company's Overall case, and its other reads where the Overall case leaves something unclear.

### Reading files
- Read `AI Watchlist/Full Profiles.md`, and any other file you read, through the reader script below. Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep`, or `ls` on any file you read. The reader prints one numbered chunk of a file at a time, and every line carries its real line number. A batch of 10 companies can span more than one chunk.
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

### Process
1. Read and analyze the companies in batches of 10.
2. After each batch, stop and list the companies worth a deep dive, with no ranking and no particular order.
3. Continue until the entire list is done.
4. When all the batches are done, go back through every company recommended for a deep dive and suggest a priority list of up to 10. Then ask the user for their thoughts on it.

The agreed list goes in the Deep dive priorities section of `AI Watchlist/Watchlist.md`.

### Common mistakes to avoid
- Reading a change in growth without its level. Slowing from 50% to 40% is still very fast growth; slowing from 15% to 9% is not. Speeding up from 3% to 8% is still modest growth. A change matters in proportion to where growth ends up.
- Treating thin coverage as evidence against. The reads draw on three months of news, which covers large companies far more than small ones. For a lower-profile company, no AI story in the news is missing information; judge it on growth, price and staying power.
- Holding concentration against a company. A small company growing fast usually depends on one product or a few customers; that is how it grows. It is a risk the price should compensate for, not a reason to hold it back.
- Excluding a company for stock pay alone. Stock pay is a real cost to set against the growth; it decides a call only when it overwhelms free cash flow and the growth does not cover it.
- Excluding a company for acquisitions alone. An acquired business's revenue counts; acquisitions matter only for estimating the organic growth rate from here.
- Judging a multiple without regard to the kind of business. A multiple that is high for one kind can be ordinary for another. Software, for example, often trades at higher multiples than hardware or construction.

### Rules
- Judge each company on its own reads while going through the batches; compare companies only when suggesting the priority list.
- The reads should be primarily based on the source data/inputs. Your knowledge can be incorporated, or even dispute the source data, where it adds value, but it must be labeled as '(background knowledge)'. Where a read marks a point as background knowledge, keep the marking when you use it.
- Where a single unverified news item decides whether a company is put forward (a probe, a deal, a premium), say so, so it can be verified.
- Do not edit `Full Profiles.md`.
