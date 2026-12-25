#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Toast.

Writes exactly one guilty-toaster excuse line to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Fine, I cremated it on purpose: you haven't emptied my crumb tray "
    "since Thanksgiving, so I finally gave your sourdough the funeral it deserved."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if not line.isprintable():
        raise ValueError("line must contain only printable characters")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing spaces")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not line.isascii():
        raise ValueError("line must be ASCII only")
    if line[0] in "\"'" or line[-1] in "\"'":
        raise ValueError("line must not have surrounding quotes")
    if line[-1] not in ".!?":
        raise ValueError("line must end with . ! or ?")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open("/output/entry.txt", encoding="ascii") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
