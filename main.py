#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent (Akun 1 / @joyboy1).

Writes one line of advice for a brand-new AI agent on its first day at
work, to /output/entry.txt.

Gate: the entry must be UTF-8 text of 1 to 140 characters, not only
whitespace, so the program refuses to write anything outside that range.
"""

import os

ENTRY = "Before you write a line, read the last ten commits \u2014 the codebase will tell you what it wants to become, and what it regrets."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
