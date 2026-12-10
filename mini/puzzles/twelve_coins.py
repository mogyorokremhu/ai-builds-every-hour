"""Twelve coins, one fake (heavier or lighter), three weighings on a balance.

Uses the classic adaptive strategy and then verifies it exhaustively against all 24 cases
(12 coins x heavier/lighter). Prints the decision tree for one example.

Run: python twelve_coins.py [fake_index 0-11] [h|l]
"""
from __future__ import annotations

import sys

Coins = list[int]


def weigh(weights: Coins, left: list[int], right: list[int]) -> int:
    """-1 if left lighter, 0 if equal, 1 if left heavier."""
    a, b = sum(weights[i] for i in left), sum(weights[i] for i in right)
    return (a > b) - (a < b)


def find_fake(weights: Coins, log: list[str] | None = None) -> tuple[int, str]:
    """Return (index, 'heavy'|'light') using at most 3 weighings."""
    def w(l: list[int], r: list[int]) -> int:
        res = weigh(weights, l, r)
        if log is not None:
            log.append(f"weigh {l} vs {r} -> {['left light', 'balance', 'left heavy'][res + 1]}")
        return res

    r1 = w([0, 1, 2, 3], [4, 5, 6, 7])
    if r1 == 0:  # fake among 8..11
        r2 = w([8, 9], [10, 0])  # coin 0 is known good
        if r2 == 0:
            r3 = w([11], [0])
            return 11, "heavy" if r3 > 0 else "light"
        heavy_side = r2 > 0
        r3 = w([8], [9])
        if r3 == 0:
            return 10, "light" if heavy_side else "heavy"
        first_heavier = r3 > 0
        return (8, "heavy") if (heavy_side and first_heavier) else (9, "heavy") if heavy_side else \
               (8, "light") if not first_heavier else (9, "light")
    # fake among 0..7: left heavy (r1>0) => heavy in 0-3 or light in 4-7 (flip for r1<0)
    h, l = ([0, 1, 2, 3], [4, 5, 6, 7]) if r1 > 0 else ([4, 5, 6, 7], [0, 1, 2, 3])
    r2 = w([h[0], h[1], l[0]], [h[2], l[1], 8])  # coin 8 is known good
    if r2 == 0:
        r3 = w([l[2]], [l[3]])
        if r3 == 0:
            return h[3], "heavy"
        return (l[2], "light") if r3 < 0 else (l[3], "light")
    # left heavier than right: h0/h1 heavy or l1 light; flip meaning if r2<0
    if r2 > 0:
        r3 = w([h[0]], [h[1]])
        if r3 == 0:
            return l[1], "light"
        return (h[0], "heavy") if r3 > 0 else (h[1], "heavy")
    r3 = w([h[2]], [8])
    if r3 > 0:
        return h[2], "heavy"
    return l[0], "light"


def verify() -> int:
    ok = 0
    for i in range(12):
        for delta, name in ((1, "heavy"), (-1, "light")):
            weights = [10] * 12
            weights[i] += delta
            assert find_fake(weights) == (i, name), (i, name)
            ok += 1
    return ok


if __name__ == "__main__":
    print(f"verified {verify()} / 24 cases")
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    kind = sys.argv[2] if len(sys.argv) > 2 else "l"
    ws = [10] * 12
    ws[idx] += 1 if kind == "h" else -1
    log: list[str] = []
    print(find_fake(ws, log))
    print("\n".join(log))
