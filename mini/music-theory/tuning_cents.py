"""Cents difference between just-intonation and equal-tempered intervals."""
from math import log2

JUST = {"major 3rd": 5 / 4, "perfect 4th": 4 / 3, "perfect 5th": 3 / 2, "major 6th": 5 / 3}
SEMIS = {"major 3rd": 4, "perfect 4th": 5, "perfect 5th": 7, "major 6th": 9}


def cents(ratio: float) -> float:
    return 1200 * log2(ratio)


if __name__ == "__main__":
    for name, r in JUST.items():
        print(f"{name}: just {cents(r):7.2f}c, equal {SEMIS[name] * 100}c, diff {cents(r) - SEMIS[name] * 100:+.2f}c")
