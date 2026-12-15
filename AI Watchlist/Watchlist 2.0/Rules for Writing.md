# Rules for Writing

## Design
- Before designing a step, break it into its separate jobs. For each job, ask what it needs and what it must produce. Give each job its own piece unless combining is clearly simpler. When problems keep appearing, check whether they are symptoms of the design before patching them.
- Prefer the simplest design that works. Do not add logic that will be hard to follow or change later; one visible setting beats a rule derived from other settings.

## Self-checks
Show these in every response:
1. What is the feedback pointing at? Change only that.
2. Is it a question or an instruction?
3. Is existing material being used as context only, not as a template?
4. Is every agreed decision still in, with nothing reversed?
5. Is it internally consistent?
6. Do I actually agree? If not, push back.
7. Is it built top-down: objective, then question, then criteria?
8. First principles: what jobs are involved, and what does each need? Is it modular and as simple as possible?
9. Am I jumping ahead of what has been settled?
10. Have I checked every assumption against the files themselves? Never state what a file or script contains without reading it.

## Prompts

### Order of work
- Write the objective first, then the one question that states it, then the criteria that follow from the question. Never build the question from existing rule text.
- Agree the structure and its pieces before drafting. Say where each piece comes from: copied, adapted or new.
- Before showing a draft, read it as a model seeing it for the first time, and list every point where it would have to guess.

### The question
- The opening is one plain question that says what the step is for. Rules and limits go in the criteria, not in the question.
- The steps, criteria and common mistakes support the question.

### Guidance
- Give the minimum the model needs. Add a criterion only to correct a mistake it is known to make. Over-prescribing is the main way prompts fail.
- Helpful redundancy is good: repeat key points where the model needs them, as long as the repeats do not conflict. Do not cut a point only because it appears elsewhere.
- Do not lead the model toward an outcome. Give neutral criteria and let the decision come from the evidence.
- When judging potential, such as growth or AI role, do not favour what already shows in results. Weigh a company's position and what it could reasonably do.
- Define every output the prompt asks for: what it means and what it should focus on, without prescribing every detail. A section name alone is not a definition. Where a step points to a definition elsewhere in the prompt, say so explicitly.

### Format
- Use whatever format is easiest for the model to digest: bullets, short paragraphs or numbered steps. Keep the sections consistent across prompts: opening question, Inputs, Reading files, Steps, Output, Common mistakes to avoid, Rules, scripts.
- Read every file with the **`Reader Script`**, unless the prompt states a reason not to (the description pass reads one section of `AI Sub-Sectors.md` with its **`Section Script`**).
- Use the shared prompt text below word for word wherever it applies.
- Describe each file at a high level: what it is and how to use it.
- Always mark a script as a script: a bold code name (**`Reader Script`**), the exact command where it is run, and where it is in the prompt. Never refer to a script in plain text.
- Refer to files by name, in code format. Use a path only where the model cannot act without it.
- Refer to another section of the prompt by its name in bold, followed by "section": as defined in the **Output** section.

### Shared prompt text

**`AI Sub-Sectors.md`, in Inputs** (followed, where needed, by one sentence on how the prompt uses it):
> **`AI Sub-Sectors.md`:** describes each AI sub-sector: what it is, the companies in it, and its upside and downsides.

**Reading a file, in a step:**
> Read `<file>` in full with the **`Reader Script`** (at the end of this prompt), run as:
> `python3 - "<path>" <chunk number> <<'PY'`

**Reading files section, after Inputs:**
> ## Reading files
> - Read every file with the **`Reader Script`** (at the end of this prompt). Do not use the Read tool, and do not run `head`, `cat`, `tail`, `grep` or `ls` on any file you read.
> - Run it exactly as written: as a single inline command, every time, pasted from this prompt into the command. Do not save it to a file, run a saved copy, split it up or edit it. The only things you supply are the path and the chunk number.
> - Start at chunk 1 and continue in sequence through the last chunk, the one marked "end of file". Each chunk's header says which chunk it is and how many there are in total.
> - Run one chunk per command, and wait for each chunk's output before running the next. Do not loop or run several chunks together.
> - Never assume a chunk's contents or skip ahead.

**Reader Script, at the end of the prompt:**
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

### Working with examples
- Reread every source prompt in full before writing. Memory and summaries are not enough.
- Take the content and lessons that fit the task, and say what was taken and why.
- Test every item carried over from another prompt, or from an earlier draft, against the prompt it is going into. Keep it only if it still applies there, and rewrite it to fit.

### Working with the user
- A question is a question. Answer it with a recommendation; do not act on it as an instruction.
- Change only what the feedback points at, and keep every agreed decision. List the decisions and check each draft against them.
- Push back with reasons when you disagree. Agreeing to please wastes rounds.
- Keep replies short, one point at a time.

## Scripts
- Each prompt and script stands on its own.
- Name every script and output file specifically and explicitly, so it is clear what each one is and which step it belongs to. Script arguments can repeat across scripts.
- Write a step's main outputs to the top of `output/` and its working files to a subfolder for that step. Keep working files that are useful for provenance or training; remove the rest. List every file in the README.
- A script contains only what it needs to run, plus comments that help someone run or edit it. No history, commentary or references to other files.
- Test every script after any change, and show the exact test for approval before running it. Keep test files only while they are useful for later tests, then delete them.
