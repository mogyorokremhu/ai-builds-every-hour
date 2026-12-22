"""Count bead moves needed to set a number on a soroban (1 heaven + 4 earth beads per rod)."""
from __future__ import annotations


def rod_moves(digit: int) -> int:
    """Beads pushed toward the beam to show one digit 0-9."""
    if not 0 <= digit <= 9:
        raise ValueError("digit must be 0-9")
    return (1 if digit >= 5 else 0) + digit % 5


def number_moves(n: int) -> int:
    """Total beads moved to set n from a cleared frame."""
    return sum(rod_moves(int(c)) for c in str(abs(n)))


def transition_moves(old: int, new: int) -> int:
    """Beads moved going directly from one set number to another, rod by rod."""
    a, b = str(old), str(new)
    width = max(len(a), len(b))
    a, b = a.zfill(width), b.zfill(width)
    total = 0
    for x, y in zip(a, b):
        hx, ex = int(x) >= 5, int(x) % 5
        hy, ey = int(y) >= 5, int(y) % 5
        total += (hx != hy) + abs(ex - ey)
    return total


if __name__ == "__main__":
    print("set 2026:", number_moves(2026))
    print("2026 -> 2027:", transition_moves(2026, 2027))
    print("999 -> 1000:", transition_moves(999, 1000))
