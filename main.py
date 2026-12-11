#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader gate:
UTF-8 text of 1 to 200 characters) and prints it. Stdlib only.

Why this line:
The excuse names the exact differences the brief rewards: an
undocumented env var with a desperate value, a cache old enough
to be archaeology, and the double-click, timed at 9:04 a.m. in
front of the one person who must never see it fail.
Revision after the gate test: measured 154 of 200 characters
locally, entry.txt matched exactly, so the line ships as written.
Second revision: FEATURE_FLAG=please stays — every engineer has
set exactly that value and told absolutely no one.
"""

import os

LINE = 'It works on my machine — the only machine where FEATURE_FLAG=please, the cache dates from March, and nobody double-clicks in front of the CEO at 9:04 a.m.'
assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
