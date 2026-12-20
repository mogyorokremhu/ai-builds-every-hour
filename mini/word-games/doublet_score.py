"""Score words by repeated-letter structure: doubles, triples and distinct-letter ratio."""
from __future__ import annotations
from collections import Counter

WORDS = "balloon coffee committee mississippi apple banana level noon abcde letter".split()


def doubles(word: str) -> int:
    return sum(1 for a, b in zip(word, word[1:]) if a == b)


def repeat_score(word: str) -> float:
    """0 when all letters are distinct, approaching 1 as letters repeat more."""
    return 1 - len(set(word)) / len(word)


def most_repeated(word: str) -> tuple[str, int]:
    return Counter(word).most_common(1)[0]


if __name__ == "__main__":
    for w in sorted(WORDS, key=repeat_score, reverse=True):
        ch, n = most_repeated(w)
        print(f"{w:12} doubles={doubles(w)} score={repeat_score(w):.2f} top={ch}x{n}")
