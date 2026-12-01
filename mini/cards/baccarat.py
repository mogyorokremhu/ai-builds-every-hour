"""Baccarat (punto banco) simulation with the standard third-card rules."""
import random

VAL = {r: (0 if r >= 10 else r) for r in range(1, 14)}


def total(hand):
    return sum(VAL[c] for c in hand) % 10


def deal(rng: random.Random) -> str:
    shoe = [r for r in range(1, 14) for _ in range(32)]
    rng.shuffle(shoe)
    p, b = [shoe.pop(), shoe.pop()], [shoe.pop(), shoe.pop()]
    if total(p) < 8 and total(b) < 8:
        p3 = None
        if total(p) <= 5:
            p3 = shoe.pop()
            p.append(p3)
        bt = total(b)
        if p3 is None:
            draw = bt <= 5
        else:
            v = VAL[p3]
            draw = (bt <= 2 or (bt == 3 and v != 8) or (bt == 4 and 2 <= v <= 7)
                    or (bt == 5 and 4 <= v <= 7) or (bt == 6 and v in (6, 7)))
        if draw:
            b.append(shoe.pop())
    tp, tb = total(p), total(b)
    return "player" if tp > tb else "banker" if tb > tp else "tie"


if __name__ == "__main__":
    rng = random.Random(3)
    n = 20000
    res = [deal(rng) for _ in range(n)]
    for k in ("player", "banker", "tie"):
        print(f"{k:>6}: {res.count(k) / n:.3f}")
