#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to a coding agent's job by 2027
to /output/entry.txt. Deterministic, no network, no secrets.
The byte tie-break counts every byte, so the output is written
with no trailing newline.
"""
import os

# The entry line itself: byte-identical output, exactly 81 bytes.
LINE = "By 2027, the AI will push Mara's 3 a.m. deploy, then git blame the outage on her."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the bytes tie-break counts every byte.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
