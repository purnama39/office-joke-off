#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry."""

import os

LINE = "Our daily stand-up has done wonders for my posture and absolutely nothing for the project."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
