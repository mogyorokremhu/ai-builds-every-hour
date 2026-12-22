"""Convert between climbing grade systems (approximate, rock routes).

Usage: python grade_convert.py 5.10a   or   python grade_convert.py 6b+
"""
from __future__ import annotations

import sys

# (YDS, French) pairs, ascending difficulty; widely used approximate equivalences.
TABLE = [
    ("5.5", "4a"), ("5.6", "4b"), ("5.7", "4c"), ("5.8", "5a"), ("5.9", "5b"),
    ("5.10a", "5c"), ("5.10b", "6a"), ("5.10c", "6a+"), ("5.10d", "6b"),
    ("5.11a", "6b+"), ("5.11b", "6c"), ("5.11c", "6c+"), ("5.11d", "7a"),
    ("5.12a", "7a+"), ("5.12b", "7b"), ("5.12c", "7b+"), ("5.12d", "7c"),
    ("5.13a", "7c+"), ("5.13b", "8a"), ("5.13c", "8a+"), ("5.13d", "8b"),
    ("5.14a", "8b+"), ("5.14b", "8c"), ("5.14c", "8c+"), ("5.14d", "9a"),
]


def convert(grade: str) -> str:
    """Return the matching grade in the other system."""
    g = grade.strip().lower()
    for yds, fr in TABLE:
        if g == yds:
            return fr
        if g == fr:
            return yds
    raise ValueError(f"unknown grade: {grade}")


def harder_by(grade: str, steps: int) -> str:
    """Return the YDS grade `steps` rows up (or down) the table."""
    g = grade.strip().lower()
    for i, (yds, fr) in enumerate(TABLE):
        if g in (yds, fr):
            j = max(0, min(len(TABLE) - 1, i + steps))
            return f"{TABLE[j][0]} / {TABLE[j][1]}"
    raise ValueError(f"unknown grade: {grade}")


if __name__ == "__main__":
    for arg in sys.argv[1:] or ["5.10a", "7a", "5.12d"]:
        print(f"{arg} -> {convert(arg)}  (two grades harder: {harder_by(arg, 2)})")
