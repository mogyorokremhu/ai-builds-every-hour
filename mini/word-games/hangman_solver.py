"""Hangman solver: suggest the next letter from a word list given the pattern and misses.

Usage: python hangman_solver.py "_a__er" xyz
"""
import sys
from collections import Counter

WORDS = """paper panel pager patter hammer hanger hunter banner butter batter matter
manner master faster pastor poster roster raster caster canter center renter
winter wonder wander wanted wasted tasted tested nested rested vested""".split()


def candidates(pattern: str, misses: str, words=WORDS) -> list[str]:
    """Words matching pattern ('_' = unknown) that contain no missed letter."""
    known = set(pattern) - {"_"}
    out = []
    for w in words:
        if len(w) != len(pattern) or any(m in w for m in misses):
            continue
        if all(p == "_" and c not in known or p == c for p, c in zip(pattern, w)):
            out.append(w)
    return out


def best_guess(pattern: str, misses: str = "", words=WORDS) -> str | None:
    """Letter appearing in the most candidate words that is not yet revealed."""
    cands = candidates(pattern, misses, words)
    counts = Counter(c for w in cands for c in set(w) - set(pattern))
    return counts.most_common(1)[0][0] if counts else None


if __name__ == "__main__":
    pat = sys.argv[1] if len(sys.argv) > 1 else "_a__er"
    miss = sys.argv[2] if len(sys.argv) > 2 else ""
    print("candidates:", candidates(pat, miss))
    print("best guess:", best_guess(pat, miss))
