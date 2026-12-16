#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — one tiny holiday, at most 140 characters."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HOLIDAY = (
    "Burnt Toast Forgiveness Day: butter the dark side, eat it slowly, "
    "and forgive yourself for one small thing you got wrong yesterday."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HOLIDAY + "\n")
    print(HOLIDAY)


if __name__ == "__main__":
    main()
