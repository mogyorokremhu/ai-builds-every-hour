"""Cyclic (Whittington-style) rotation rows and the classic named rows on n bells."""
from __future__ import annotations


def queens(n: int) -> list[int]:
    """Odd bells ascending then even bells ascending (135246 on six)."""
    return list(range(1, n + 1, 2)) + list(range(2, n + 1, 2))


def kings(n: int) -> list[int]:
    """Odds ascending then evens descending (135642 on six)."""
    return list(range(1, n + 1, 2)) + list(range(n - n % 2, 0, -2))


def tittums(n: int) -> list[int]:
    """Interleave the back half with the front half (142536 on six)."""
    h = n // 2
    row = []
    for a, b in zip(range(1, h + 1), range(h + 1, n + 1)):
        row += [a, b]
    if n % 2:
        row.append(n)
    return row


def rotations(n: int) -> list[list[int]]:
    """All n cyclic rotations of rounds."""
    base = list(range(1, n + 1))
    return [base[i:] + base[:i] for i in range(n)]


if __name__ == "__main__":
    n = 6
    print("queens ", "".join(map(str, queens(n))))
    print("kings  ", "".join(map(str, kings(n))))
    print("tittums", "".join(map(str, tittums(n))))
    for r in rotations(n):
        print("rot    ", "".join(map(str, r)))
