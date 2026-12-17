#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Angle: a lowercase text-message voice — guilt first ("i'm not mad"),
then the reversal ("i'm just crispy"), closing on a quiet threat
("haunting your next succulent"). The forgotten week is built into
the joke itself ("day 7, no water") rather than explained around it.
"""

import os

LINE = (
    "hey, it's your plant. day 7, no water. i'm not mad, i'm just "
    "crispy — water me tonight or i'm haunting your next succulent."
)


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line must be 1-160 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    # Explicit UTF-8: the line contains an em dash, and the entry
    # must not depend on the runner's locale default encoding.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
