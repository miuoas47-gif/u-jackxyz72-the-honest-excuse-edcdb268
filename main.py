#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline."""

import os
from pathlib import Path

LINE = (
    "Sorry, I missed it polishing the easy 90% all week "
    "to avoid admitting the last 10% scared me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
