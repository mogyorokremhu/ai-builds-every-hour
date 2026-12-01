"""Farkle dice: compares bank-at-N strategies. Run: python farkle.py"""
import random
from collections import Counter


def score(dice):
    """Score a roll; return (points, dice_used)."""
    c = Counter(dice)
    pts = used = 0
    if sorted(c.values()) == [1] * 6:
        return 1500, 6
    if sorted(c.values()) == [2, 2, 2]:
        return 1500, 6
    for v, n in c.items():
        if n >= 3:
            base = 1000 if v == 1 else v * 100
            pts += base * (n - 2)
            used += n
        else:
            if v == 1:
                pts += 100 * n
                used += n
            elif v == 5:
                pts += 50 * n
                used += n
    return pts, used


def turn(threshold, rng):
    total, n = 0, 6
    while True:
        roll = [rng.randint(1, 6) for _ in range(n)]
        pts, used = score(roll)
        if pts == 0:
            return 0
        total += pts
        n = 6 if used == n else n - used
        if total >= threshold or n <= 1 and total >= 300:
            return total


def game(t1, t2, rng, target=5000):
    s = [0, 0]
    t = [t1, t2]
    p = 0
    while max(s) < target:
        s[p] += turn(t[p], rng)
        p = 1 - p
    return 0 if s[0] >= target else 1


if __name__ == "__main__":
    rng = random.Random(7)
    ths = [300, 500, 1000, 2000]
    print("row beats col (%), 200 games each")
    for a in ths:
        print(a, [round(100 * sum(game(a, b, rng) == 0 for _ in range(200)) / 200) for b in ths])
