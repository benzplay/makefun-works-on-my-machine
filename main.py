#!/usr/bin/env python3
"""The classic excuse, itemised, for make.fun.

A vague excuse is forgettable; an inventory is funny. So the
line lists the three accomplices every local machine hides: an
env var set to please, a cache old enough to have its own
memories, and a demo audience that has never once double-
clicked. The 9:04 a.m. timestamp and the CEO make the failure
feel witnessed, which is exactly when this sentence gets said.
Gate is 200 characters; the excuse confesses in 154.
"""

import os
from pathlib import Path

EXCUSE = 'It works on my machine — the only machine where FEATURE_FLAG=please, the cache dates from March, and nobody double-clicks in front of the CEO at 9:04 a.m.'
assert 1 <= len(EXCUSE) <= 200


def confess() -> Path:
    room = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    room.mkdir(parents=True, exist_ok=True)
    statement = room / "entry.txt"
    statement.write_text(EXCUSE + "\n", encoding="utf-8")
    statement.chmod(0o644)
    print(EXCUSE)
    return statement


if __name__ == "__main__":
    confess()
