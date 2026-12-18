#!/usr/bin/env python3
"""The umbrella's excuse — one line, written deterministically."""

import os

LINE = (
    "I didn't vanish — I clocked out after the wind flipped me inside out, "
    "bent three ribs, and a taxi offered a dry seat, no grip, and no questions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
