"""Stern-Brocot tree: path to any positive fraction as a string of L/R moves.

python stern_brocot.py 7/5 3/8
"""
import sys
from fractions import Fraction


def path(target: Fraction) -> str:
    """Moves from the root 1/1: 'L' goes to a smaller fraction, 'R' to a larger one."""
    lo_n, lo_d, hi_n, hi_d = 0, 1, 1, 0
    moves = []
    while True:
        mn, md = lo_n + hi_n, lo_d + hi_d
        cur = Fraction(mn, md)
        if cur == target:
            return "".join(moves)
        if target < cur:
            hi_n, hi_d = mn, md
            moves.append("L")
        else:
            lo_n, lo_d = mn, md
            moves.append("R")


def from_path(moves: str) -> Fraction:
    """Inverse of `path`."""
    lo_n, lo_d, hi_n, hi_d = 0, 1, 1, 0
    for m in moves:
        mn, md = lo_n + hi_n, lo_d + hi_d
        if m == "L":
            hi_n, hi_d = mn, md
        else:
            lo_n, lo_d = mn, md
    return Fraction(lo_n + hi_n, lo_d + hi_d)


if __name__ == "__main__":
    for arg in sys.argv[1:] or ["7/5", "3/8"]:
        f = Fraction(arg)
        p = path(f)
        assert from_path(p) == f
        print(f"{f}: {p or '(root)'}")
