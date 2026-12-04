"""Cribbage hand scorer: fifteens, pairs, runs, flush and nobs."""
from itertools import combinations
from collections import Counter

RANKS = "A23456789TJQK"


def parse(s: str):
    """'AS 5H 5D JC' -> [(rank_index 1..13, suit)]."""
    return [(RANKS.index(c[0].upper()) + 1, c[1].upper()) for c in s.split()]


def score(hand, starter, crib=False):
    cards = hand + [starter]
    pts = {}
    pts["fifteens"] = 2 * sum(
        1 for n in range(2, 6) for c in combinations(cards, n)
        if sum(min(r, 10) for r, _ in c) == 15)
    cnt = Counter(r for r, _ in cards)
    pts["pairs"] = sum(n * (n - 1) for n in cnt.values())
    runs = 0
    for n in (5, 4, 3):
        for c in combinations(cards, n):
            rs = sorted(r for r, _ in c)
            if rs == list(range(rs[0], rs[0] + n)):
                runs += n
        if runs:
            break
    pts["runs"] = runs
    suits = {s for _, s in hand}
    flush = 0
    if len(suits) == 1:
        if starter[1] in suits:
            flush = 5
        elif not crib:
            flush = 4
    pts["flush"] = flush
    pts["nobs"] = 1 if any(r == 11 and s == starter[1] for r, s in hand) else 0
    return sum(pts.values()), pts


if __name__ == "__main__":
    for h, st in [("5H 5D 5S JC", "5C"), ("4H 5H 6H 7H", "2C"), ("JH 2C 3D 4S", "9H")]:
        total, detail = score(parse(h), parse(st)[0])
        print(h, "+", st, "=", total, detail)
