"""Longest run of consecutive Major Arcana cards when the whole deck is shuffled. Usage: python major_streaks.py [trials]"""
import random
import sys
from deck import build_deck, MAJOR


def longest_streak(cards: list, majors: set) -> int:
    best = cur = 0
    for c in cards:
        cur = cur + 1 if c in majors else 0
        best = max(best, cur)
    return best


def simulate(trials: int, seed: int = 3) -> dict[int, int]:
    rng = random.Random(seed)
    deck, majors = build_deck(), set(MAJOR)
    hist: dict[int, int] = {}
    for _ in range(trials):
        rng.shuffle(deck)
        k = longest_streak(deck, majors)
        hist[k] = hist.get(k, 0) + 1
    return hist


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    for k, v in sorted(simulate(n).items()):
        print(f"{k:2d} {'#' * (60 * v // n)} {v / n:.3f}")
