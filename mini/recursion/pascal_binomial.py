"""Recursive Pascal triangle rows and memoised binomial coefficients."""
from functools import lru_cache


@lru_cache(maxsize=None)
def binom(n: int, k: int) -> int:
    """C(n, k) via Pascal's rule."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return binom(n - 1, k - 1) + binom(n - 1, k)


def row(n: int) -> list[int]:
    """Row n of Pascal's triangle."""
    return [binom(n, k) for k in range(n + 1)]


if __name__ == "__main__":
    for n in range(8):
        print(" ".join(map(str, row(n))).center(30))
    assert binom(30, 15) == 155117520
    print("C(30,15) =", binom(30, 15))
