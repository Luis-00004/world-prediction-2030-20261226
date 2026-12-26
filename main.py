#!/usr/bin/env python3
"""Write Luis's one-line 2030 world prediction entry.

Angle: identity infrastructure, not gadgets. The joke lands because it
is already half true — banks and doctors treat one old phone number as
proof of who you are, so by 2030 the number becomes the heirloom nobody
dares to change. Funny on the surface, eerie underneath: your most
trusted credential is the one you inherited.

Blind QA (team, 3/3 for variant A) drove two fixes, both applied here:
institutions compressed to two (bank and doctor — dropping the delivery
app keeps the trust stakes high and the line tight), and the hand-me-down
logic made natural with "passed down like house keys", so the inheritance
reads as a physical, familiar ritual rather than an abstract claim.
"""
import os
import sys

LINE = (
    "In 2030, the family heirloom will be a phone number nobody changed "
    "since 2019, passed down like house keys because every bank and "
    "doctor still trusts it."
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
