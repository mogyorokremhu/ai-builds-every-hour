"""Build and check anagram-style cryptic clues: the fodder must be an exact anagram of the answer."""
from collections import Counter

INDICATORS = ["mixed", "broken", "wild", "confused", "scrambled", "awful", "drunk", "reworked"]


def is_anagram(fodder: str, answer: str) -> bool:
    a = Counter(c for c in fodder.lower() if c.isalpha())
    b = Counter(c for c in answer.lower() if c.isalpha())
    return a == b and fodder.lower().replace(" ", "") != answer.lower().replace(" ", "")


def make_clue(fodder: str, answer: str, indicator: str = "mixed") -> str:
    if not is_anagram(fodder, answer):
        raise ValueError(f"{fodder!r} is not an anagram of {answer!r}")
    return f"{indicator.capitalize()} {fodder.lower()} ({len(answer)})"


if __name__ == "__main__":
    for f, a in [("listen", "silent"), ("dormitory", "dirty room"), ("stop", "pots")]:
        print(make_clue(f, a.replace(" ", "")), "->", a)
    print(is_anagram("cat", "dog"))
