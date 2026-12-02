"""Scrabble word scorer with premium squares.

Usage: python scrabble_score.py quiz [DL,TW,...]  (one multiplier per letter or word)
"""
import sys

TILES = {**dict.fromkeys("aeioulnstr", 1), **dict.fromkeys("dg", 2),
         **dict.fromkeys("bcmp", 3), **dict.fromkeys("fhvwy", 4), "k": 5,
         **dict.fromkeys("jx", 8), **dict.fromkeys("qz", 10)}


def score(word: str, premiums: list[str] | None = None) -> int:
    """Score word; premiums list aligns with letters: DL, TL, DW, TW or ''."""
    premiums = premiums or []
    total, mult = 0, 1
    for i, ch in enumerate(word.lower()):
        p = premiums[i] if i < len(premiums) else ""
        v = TILES[ch]
        if p == "DL":
            v *= 2
        elif p == "TL":
            v *= 3
        elif p == "DW":
            mult *= 2
        elif p == "TW":
            mult *= 3
        total += v
    bonus = 50 if len(word) == 7 else 0
    return total * mult + bonus


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "quiz"
    prem = sys.argv[2].split(",") if len(sys.argv) > 2 else []
    print(w, score(w, prem))
