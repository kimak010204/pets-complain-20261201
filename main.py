#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes exactly one complaint, in a cat's voice, to /output/entry.txt.
Deterministic, stdlib-only, no network.

The line was picked by pairwise mock-judging 8 candidates with the
campaign's own judge brief (GLM-5.3 Flash, both orders): this line went
undefeated, beating the runner-up in both orders.
"""

import os

LINE = "He rearranged the furniture and now my 3 a.m. sprint route has a chair in it. I hit it. He laughed. He filmed it."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
