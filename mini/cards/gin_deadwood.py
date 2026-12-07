"""Gin rummy deadwood calculator: finds the meld split with minimum deadwood."""
from itertools import combinations

RANKS = "A23456789TJQK"


def value(card: str) -> int:
    """Deadwood value: A=1, face cards 10."""
    r = RANKS.index(card[0]) + 1
    return min(r, 10)


def melds(hand: list[str]) -> list[frozenset[str]]:
    """All possible sets and runs (3+ cards) within the hand."""
    out = []
    for r in RANKS:
        same = [c for c in hand if c[0] == r]
        for n in (3, 4):
            for combo in combinations(same, n):
                out.append(frozenset(combo))
    for s in "SHDC":
        idx = sorted(RANKS.index(c[0]) for c in hand if c[1] == s)
        for i in range(len(idx)):
            for j in range(i + 2, len(idx)):
                span = idx[i:j + 1]
                if span[-1] - span[0] == len(span) - 1:
                    out.append(frozenset(RANKS[k] + s for k in span))
    return out


def best_deadwood(hand: list[str]) -> int:
    """Minimum deadwood over all disjoint meld selections."""
    ms = melds(hand)
    best = sum(value(c) for c in hand)

    def go(start: int, used: frozenset[str]) -> None:
        nonlocal best
        best = min(best, sum(value(c) for c in hand if c not in used))
        for i in range(start, len(ms)):
            if not (ms[i] & used):
                go(i + 1, used | ms[i])

    go(0, frozenset())
    return best


if __name__ == "__main__":
    hand = "AS 2S 3S 7H 7D 7C KH QH JH 4D".split()
    print("hand:", " ".join(hand))
    print("deadwood:", best_deadwood(hand))
