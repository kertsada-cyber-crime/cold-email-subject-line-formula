#!/usr/bin/env python3
"""Write one reusable cold-email subject-line formula plus one filled example.

The entry is a single deterministic text written to /output/entry.txt:
a fill-in formula with four concrete slots, followed by one filled example
that follows the formula word for word. Total: 21 words, well under the
40-word limit; about 156 characters, well under the 280-character gate.
Stdlib only, no network, no input files.
"""

import os

ENTRY = (
    "Formula: Quick question, [Name]: [specific result] for [Company] by [timeframe]?\n"
    "Example: Quick question, Sara: 30% faster onboarding for Acme by March?\n"
)


def main() -> None:
    # Self-check the competition gates before writing: 1-280 chars, < 40 words.
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert len(text.split()) < 40, f"entry is {len(text.split())} words, limit is < 40"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
