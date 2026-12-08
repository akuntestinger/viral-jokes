#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to /output/entry.txt.
Deterministic, stdlib only, no network, no input files.
"""

import os
import sys

# The joke: self-deprecating and instantly relatable — everyone has been
# confronted by their own screen-time report, and the punchline lands
# because the AI does nothing at all. One line, no setup needed.
JOKE = "I asked ChatGPT to roast me, and it just showed me my screen time."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    joke = JOKE.strip()
    if not (1 <= len(joke) <= 280):
        print(f"joke length {len(joke)} out of range 1-280", file=sys.stderr)
        return 1
    if "\n" in joke or "\r" in joke:
        print("joke must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(joke)
    print(f"wrote {len(joke)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
