#!/usr/bin/env python3
"""Print one 3 a.m. refactor commit message and save it to entry.txt."""

import os
from pathlib import Path

LINE = (
    "refactor(parser): move the cursed 2019 regex into its own module, "
    "add a 'do not touch' warning, and declare the haunting properly encapsulated"
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so the file always ends with exactly one "\n",
    # regardless of platform text-mode newline translation.
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
