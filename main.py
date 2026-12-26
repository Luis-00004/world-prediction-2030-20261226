#!/usr/bin/env python3
"""Write Luis's one-line 2030 world prediction entry.

Angle: identity infrastructure, not gadgets. The joke lands because it
is already half true — banks, doctors, and delivery apps treat one old
phone number as proof of who you are, so by 2030 the number becomes
the heirloom nobody dares to change. Funny on the surface, eerie
underneath: your most trusted credential is the one you inherited.
"""
import os
import sys

LINE = (
    "In 2030, the family heirloom will be a phone number nobody changed "
    "since 2019, passed down because every bank, doctor, and delivery app "
    "still trusts it."
)


def validate(line: str) -> None:
    """Enforce the kit contract: one line, UTF-8 text, 1-180 characters."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
