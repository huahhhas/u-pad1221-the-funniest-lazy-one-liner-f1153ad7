#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes a single lazy one-liner (under the 200-character gate) to
/output/entry.txt. Standard library only, deterministic.
"""

import os

LINE = "I planned to do absolutely nothing today, but I got tired halfway through and had to take a nap."


def main():
    # Self-check against the competition gate: 1-200 characters, not
    # only whitespace, a single line about being lazy.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry outside 1-200 char gate"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
