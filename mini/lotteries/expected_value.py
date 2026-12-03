"""Expected value of a ticket given a prize table, plus a play-until-win simulation."""
import random
from math import comb

PRIZES = {3: 10, 4: 100, 5: 5000, 6: 2_000_000}  # matches -> prize
PRICE = 2.0


def expected_value(n: int = 49, k: int = 6) -> float:
    total = comb(n, k)
    ev = sum(comb(k, m) * comb(n - k, k - m) / total * p for m, p in PRIZES.items())
    return ev - PRICE


def simulate(tickets: int, n: int = 49, k: int = 6, seed: int = 1) -> float:
    rng = random.Random(seed)
    draw = set(rng.sample(range(1, n + 1), k))
    net = 0.0
    for _ in range(tickets):
        m = len(draw & set(rng.sample(range(1, n + 1), k)))
        net += PRIZES.get(m, 0) - PRICE
    return net


if __name__ == "__main__":
    print(f"EV per ticket: {expected_value():.3f}")
    print(f"Net after 10000 tickets: {simulate(10000):.2f}")
