#!/usr/bin/env python3
"""
Deep dive setup: creates the output file for a deep dive.

The file is `{TICKER} AI Deep Dive {MM-DD-YY}.md` in `analysis/stock analysis/`, dated today.
It holds a title, a Summary header, and a header for each of the 13 questions, in order.
The questions are read from `AI Deep Dive/Deep Dive Prompts.md`, so the headers always
match the prompts. The script stops without writing anything if the file already exists.

Usage:
    python3 "AI Deep Dive/scripts/deep_dive_setup.py" AVGO
"""

import os
import re
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROMPTS = os.path.join(ROOT, "AI Deep Dive", "Deep Dive Prompts.md")
OUT_DIR = os.path.join(ROOT, "analysis", "stock analysis")
QUESTION_COUNT = 13


def read_questions():
    """The numbered questions in the prompts file, in order. Sub-questions are indented, so
    only the questions themselves start a line with a number."""
    with open(PROMPTS, encoding="utf-8") as f:
        found = re.findall(r"^(\d+)\. (.+)$", f.read(), re.M)
    numbers = [int(n) for n, _ in found]
    if numbers != list(range(1, QUESTION_COUNT + 1)):
        sys.exit(f"Error: expected questions 1 to {QUESTION_COUNT} in {PROMPTS}, found {numbers}")
    return [text.strip() for _, text in found]


def main():
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 "AI Deep Dive/scripts/deep_dive_setup.py" TICKER')
    ticker = sys.argv[1].upper()
    date = datetime.now().strftime("%m-%d-%y")
    name = f"{ticker} AI Deep Dive {date}.md"
    path = os.path.join(OUT_DIR, name)
    if os.path.exists(path):
        sys.exit(f"Error: {path} already exists. Nothing was written.")

    lines = [f"# {ticker} AI Deep Dive {date}", "", "## Summary", ""]
    for i, question in enumerate(read_questions(), 1):
        lines += [f"## {i}. {question}", ""]

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Created: analysis/stock analysis/{name}")


if __name__ == "__main__":
    main()
