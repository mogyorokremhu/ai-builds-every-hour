"""Tarot numerology: reduce a birth date to a Major Arcana 'personality' and 'soul' card.
Usage: python numerology.py YYYY-MM-DD"""
import sys

from deck import MAJOR


def reduce_to_22(n: int) -> int:
    """Fold a number into 0..21 by summing digits until it fits."""
    while n > 21:
        n = sum(int(c) for c in str(n))
    return n


def cards_for(date: str) -> tuple[str, str]:
    y, m, d = (int(p) for p in date.split("-"))
    total = y + m + d
    personality = reduce_to_22(total)
    soul = sum(int(c) for c in str(personality)) if personality > 9 else personality
    return MAJOR[personality], MAJOR[soul]


if __name__ == "__main__":
    p, s = cards_for(sys.argv[1] if len(sys.argv) > 1 else "2000-01-01")
    print(f"Personality card: {p}\nSoul card:        {s}")
