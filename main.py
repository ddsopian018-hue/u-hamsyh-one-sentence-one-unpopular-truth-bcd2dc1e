#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes a single brutally honest sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library; no network, no files besides the output.
"""

import os

LINE = "Most people don't hate their job, they hate that eight hours of sitting still counts as work while the two hours of real work they did gets called slacking off."

# Gate: the line must stay one sentence and within 1-200 chars, so any
# future tweak needs a re-count before it ships.

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
