#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin pitch (one sentence, 1-160 chars)
to /output/entry.txt. Deterministic: same bytes on every run.
Stdlib only, no network, no secrets, reads nothing outside the repo.
"""

import os

ENTRY = "$TAB \u2014 the coin that closes your 47 open browser tabs, then charges you rent for the one you kept."
# The entry is exactly one sentence, 98 characters (gate: 1-160), with no
# trailing newline, so /output/entry.txt holds the judged text and nothing else.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
