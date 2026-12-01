#!/usr/bin/env python3
"""Entry program: write one excuse line to a text file.

Deterministic and dependency-free. Standard library only, no
network access, no randomness: every run writes exactly the
same bytes to entry.txt inside the output folder.

The competition gate accepts UTF-8 text of 1 to 140 characters;
the line below is 99 characters, well inside the limit.
"""

import os
from pathlib import Path


EXCUSE = (
    "Sorry, I can't make it — I'm still stuck in the last "
    "meeting, the one that should've been an email."
)


def main() -> None:
    # The grader points MAKEFUN_OUTPUT_DIR at a writable folder;
    # fall back to /output when it is not set.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
