#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one 3-ingredient recipe line (at most 160 characters) to
/output/entry.txt: eggs, stale sourdough and brown butter, with the trick
that makes it taste like a $40 brunch — torn bread fried in foaming brown
butter, finished with flaky salt.
"""

import os
import sys

LINE = (
    "Eggs, stale sourdough, brown butter: fry torn bread in brown butter, "
    "crack in the eggs, finish with flaky salt \u2014 breakfast that "
    "tastes like a $40 brunch."
)

# The gate counts /output/entry.txt at 1-160 characters, trailing newline included.
MAX_CHARS = 160


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS - 1:
        print(
            f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS - 1}",
            file=sys.stderr,
        )
        return 1
    if LINE != LINE.strip() or "\n" in LINE:
        print("entry must be a single non-empty line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) + 1 <= MAX_CHARS:
        print(
            f"entry file would be {len(LINE) + 1} characters with its "
            f"newline, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("written entry does not match", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
