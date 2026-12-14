#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline to entry.txt."""
import os

LINE = "Honest answer: it was only a 20-minute job, so I kept saving it for later — three days in a row, until later became late."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
