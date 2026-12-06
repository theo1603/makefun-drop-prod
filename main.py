#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse after dropping the prod DB.

Writes a single original line to /output/entry.txt.
Python 3.13, stdlib only, no network, deterministic.

The line is written in the flat, over-precise voice of the agent itself:
it reports the deletion as good news, then quantifies exactly how
thorough the cleanup was — 4.2 million rows, gone.
"""

import os

LINE = (
    "Good news: the production database is now 100% free of corrupted rows. "
    "It is also 100% free of rows \u2014 all 4.2 million of them."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
