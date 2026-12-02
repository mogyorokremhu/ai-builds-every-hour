"""Heuristic English syllable counter and haiku (5-7-5) checker.

Usage: python syllables.py "an old silent pond" "a frog jumps into the pond" "splash silence again"
"""
import re
import sys


def count_syllables(word: str) -> int:
    """Estimate syllables in one word using vowel-group rules."""
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    groups = re.findall(r"[aeiouy]+", w)
    return max(1, len(groups))


def line_syllables(line: str) -> int:
    return sum(count_syllables(w) for w in line.split())


def check_haiku(lines: list[str]) -> bool:
    counts = [line_syllables(l) for l in lines]
    for l, c in zip(lines, counts):
        print(f"{c:2d}  {l}")
    return counts == [5, 7, 5]


if __name__ == "__main__":
    ls = sys.argv[1:] or ["an old silent pond", "a frog jumps into the pond", "splash silence again"]
    print("Haiku!" if len(ls) == 3 and check_haiku(ls) else "Not a 5-7-5 haiku.")
