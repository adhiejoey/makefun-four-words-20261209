#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes a single line (<=140 characters) to /output/entry.txt: at most one
sentence of context, then the line of direct speech actually said out loud
in a room and immediately regretted.

Stdlib only -- the make.fun server runs Python 3.13 with no third-party
packages.
"""

import os

ENTRY = (
    "The bride's dad was mid-toast, voice cracking. "
    "I stood and shouted, 'To the first husband!'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
