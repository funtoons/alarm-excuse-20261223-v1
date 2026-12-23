#!/usr/bin/env python3
"""Write one guilty alarm-clock excuse to /output/entry.txt."""

import os

LINE = (
    "I did wake someone at 7:00 \u2014 me. Then I hit snooze on myself "
    "6 times and called it a team decision."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line of at most 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
