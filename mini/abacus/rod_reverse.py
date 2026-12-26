"""Reverse a number on the rods: swap rod i with rod n-1-i, counting the bead moves it costs."""
from __future__ import annotations


def reverse_rods(number: int) -> tuple[int, int]:
    """Return (reversed number, bead moves needed to change each rod to its new digit)."""
    digits = [int(c) for c in str(number)]
    new = digits[::-1]
    moves = 0
    for old, nw in zip(digits, new):
        moves += abs((old >= 5) - (nw >= 5)) + abs(old % 5 - nw % 5)
    return int("".join(map(str, new))), moves


def reverses_for_free(number: int) -> bool:
    """A palindromic number costs zero moves to reverse."""
    return reverse_rods(number)[1] == 0


if __name__ == "__main__":
    assert reverse_rods(1221) == (1221, 0)
    assert reverses_for_free(90909)
    assert reverse_rods(16) == (61, 2)   # heaven bead flips on each rod, earth beads match
    assert reverse_rods(50) == (5, 2)    # "50" -> "05": both rods flip a heaven bead
    assert reverse_rods(12) == (21, 2)   # 1->2 and 2->1: one earth bead each
    for n in (7, 38, 905, 12345):
        r, m = reverse_rods(n)
        print(f"{n:>6} -> {r:<6} moves={m}")
    print("ok")
