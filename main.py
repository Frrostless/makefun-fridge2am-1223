#!/usr/bin/env python3
"""The 2 AM Fridge Excuse.

make.fun bounty entry by Lime. Gate: /output/entry.txt, UTF-8,
1-100 characters, not only whitespace; the brief also keeps the
line under 15 words. The fridge itself explains why every snack
is gone at 2 AM.

Champion version, raid-ledger cluster: three raided shelves,
three empty shelves, zero snacks. The fridge keeps the count
and stamps the human a repeat offender.
Validation checks both character and word limits before writing.
"""

import os

TITLE = "Repeat Offender, 3 Shelves"
LINE = "You raided 3 shelves since midnight; 3 empty, 0 snacks. Label: repeat offender."
MAX_CHARS = 100
MAX_WORDS = 14


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line length {len(LINE)} exceeds {MAX_CHARS}"
    assert len(LINE.split()) <= MAX_WORDS, "brief keeps the line under 15 words"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip() and LINE, "entry must not be blank or padded"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
