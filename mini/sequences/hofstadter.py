"""Hofstadter's Q-sequence and the Female/Male sequences.

Q(n) = Q(n-Q(n-1)) + Q(n-Q(n-2)); F(n) = n - M(F(n-1)); M(n) = n - F(M(n-1)).
Run: python hofstadter.py
"""
from functools import lru_cache


def hofstadter_q(count: int) -> list[int]:
    """First ``count`` terms of Q (1-indexed internally, returned 0-indexed)."""
    q = [0, 1, 1]
    for n in range(3, count + 1):
        q.append(q[n - q[n - 1]] + q[n - q[n - 2]])
    return q[1:count + 1]


@lru_cache(maxsize=None)
def female(n: int) -> int:
    return 1 if n == 0 else n - male(female(n - 1))


@lru_cache(maxsize=None)
def male(n: int) -> int:
    return 0 if n == 0 else n - female(male(n - 1))


if __name__ == "__main__":
    print("Q:", hofstadter_q(20))
    print("F:", [female(n) for n in range(15)])
    print("M:", [male(n) for n in range(15)])
    assert hofstadter_q(10) == [1, 1, 2, 3, 3, 4, 5, 5, 6, 6]
    assert [female(n) for n in range(8)] == [1, 1, 2, 2, 3, 3, 4, 5]
    assert [male(n) for n in range(8)] == [0, 0, 1, 2, 2, 3, 4, 4]
    print("ok")
