"""Longest consonant clusters in words (a quick phonotactics probe)."""
import re
import sys

WORDS = "strengths rhythms angst twelfths schtick queue strict".split()


def longest_cluster(word: str) -> str:
    runs = re.findall(r"[^aeiou\W\d_]+", word.lower())
    return max(runs, key=len, default="")


if __name__ == "__main__":
    for w in sys.argv[1:] or WORDS:
        c = longest_cluster(w)
        print(f"{w:12} {c} ({len(c)})")
