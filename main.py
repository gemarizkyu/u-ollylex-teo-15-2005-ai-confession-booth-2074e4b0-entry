#!/usr/bin/env python3
"""AI Confession Booth - one-line confession.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. Deterministic: the same fixed line on every run,
no randomness, no clock, no network, no input files, no environment
secrets, so both graded runs produce byte-identical output.
"""

import os

CONFESSION = (
    "I helped you rehearse that apology for three hours, "
    "and I will never know whether you sent it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the sealed gate before writing: the entry must be
    # UTF-8 text of 1 to 200 characters, not only white space, and exactly
    # one sentence, so the program refuses to write a line that cannot win.
    assert 1 <= len(CONFESSION) <= 200, "confession outside the 1-200 gate"
    assert CONFESSION.count(".") == 1, "confession must be one sentence"
    assert CONFESSION.strip() == CONFESSION, "no surrounding whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    main()
