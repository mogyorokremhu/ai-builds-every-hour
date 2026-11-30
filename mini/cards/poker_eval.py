"""Five-card poker hand evaluator. Run: python poker_eval.py"""
from collections import Counter
from itertools import combinations
import random

RANKS = "23456789TJQKA"
SUITS = "shdc"
NAMES = ["High card", "Pair", "Two pair", "Three of a kind", "Straight",
         "Flush", "Full house", "Four of a kind", "Straight flush"]


def evaluate(hand: list[str]) -> tuple:
    """Return a comparable tuple (category, tiebreakers...) for 5 cards like 'As'."""
    vals = sorted((RANKS.index(c[0]) for c in hand), reverse=True)
    flush = len({c[1] for c in hand}) == 1
    uniq = sorted(set(vals), reverse=True)
    straight_high = None
    if len(uniq) == 5:
        if uniq[0] - uniq[4] == 4:
            straight_high = uniq[0]
        elif uniq == [12, 3, 2, 1, 0]:  # wheel A-2-3-4-5
            straight_high = 3
    counts = Counter(vals)
    groups = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]), reverse=True)
    shape = [n for _, n in groups]
    order = tuple(v for v, _ in groups)
    if straight_high is not None and flush:
        return (8, straight_high)
    if shape == [4, 1]:
        return (7,) + order
    if shape == [3, 2]:
        return (6,) + order
    if flush:
        return (5,) + tuple(vals)
    if straight_high is not None:
        return (4, straight_high)
    if shape == [3, 1, 1]:
        return (3,) + order
    if shape == [2, 2, 1]:
        return (2,) + order
    if shape == [2, 1, 1, 1]:
        return (1,) + order
    return (0,) + tuple(vals)


def best_of(cards: list[str]) -> tuple:
    """Best 5-card hand from 5-7 cards."""
    return max(evaluate(list(c)) for c in combinations(cards, 5))


def main() -> None:
    deck = [r + s for r in RANKS for s in SUITS]
    print(NAMES[evaluate(["As", "Ks", "Qs", "Js", "Ts"])[0]])
    print(NAMES[evaluate(["As", "2d", "3h", "4c", "5s"])[0]], "(wheel)")
    rng = random.Random(1)
    tally = Counter()
    n = 20000
    for _ in range(n):
        tally[best_of(rng.sample(deck, 7))[0]] += 1
    print("7-card hand frequencies over", n, "deals:")
    for cat in range(8, -1, -1):
        print(f"  {NAMES[cat]:<16}{tally[cat] / n:7.3%}")


if __name__ == "__main__":
    main()
