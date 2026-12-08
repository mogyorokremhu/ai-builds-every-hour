"""Sentence length distribution: mean, longest and a text histogram."""
import re
from statistics import mean


def sentence_lengths(text: str) -> list[int]:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [len(p.split()) for p in parts if p]


if __name__ == "__main__":
    t = "Short one. This sentence is a little bit longer than that! Is it? Yes, it certainly is quite long indeed."
    ls = sentence_lengths(t)
    print("mean", round(mean(ls), 1), "max", max(ls))
    for n in sorted(set(ls)):
        print(f"{n:2d} {'#' * ls.count(n)}")
    assert ls == [2, 9, 2, 7]
