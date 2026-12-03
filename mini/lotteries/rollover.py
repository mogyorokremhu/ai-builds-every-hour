"""Simulate a jackpot rolling over: growth of the pot and chance it is won."""
import random
from math import comb


def simulate(n=49, k=6, tickets_per_draw=10_000_000, base=2_000_000,
             sales_share=0.5, price=2.0, draws=20, seed=1):
    """Return list of (draw, jackpot, won) tuples until won or draws exhausted."""
    rng = random.Random(seed)
    p_win = 1 - (1 - 1 / comb(n, k)) ** tickets_per_draw
    jackpot = base
    out = []
    for d in range(1, draws + 1):
        won = rng.random() < p_win
        out.append((d, jackpot, won))
        if won:
            break
        jackpot += tickets_per_draw * price * sales_share
    return out


if __name__ == "__main__":
    for d, j, won in simulate():
        print(f"draw {d:2d}: jackpot {j:>14,.0f} {'WON' if won else ''}")
