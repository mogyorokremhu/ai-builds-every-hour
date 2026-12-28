"""Marble bag odds: chance of drawing k reds in n draws without replacement (hypergeometric)."""
from math import comb


def odds(red: int, blue: int, n: int, k: int) -> float:
    return comb(red, k) * comb(blue, n - k) / comb(red + blue, n)


if __name__ == "__main__":
    red, blue, n = 6, 9, 4
    total = 0.0
    for k in range(n + 1):
        p = odds(red, blue, n, k)
        total += p
        print(f"{k} red of {n}: {p:6.2%} " + "#" * round(p * 60))
    print(f"sum = {total:.4f}")
