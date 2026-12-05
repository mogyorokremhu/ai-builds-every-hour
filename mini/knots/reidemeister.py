"""Reidemeister I/II moves on a braid word (a simple braid-word simplifier).

Free reduction removes adjacent s_i s_i^-1 pairs (a Reidemeister II move);
far commutation lets distant generators be reordered.

Usage: python reidemeister.py 1 2 -2 -1 3
"""
import sys


def free_reduce(word: list[int]) -> list[int]:
    """Cancel adjacent inverse pairs repeatedly."""
    out: list[int] = []
    for g in word:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return out


def commute_sort(word: list[int]) -> list[int]:
    """Bubble-sort generators that commute (|i-j| >= 2) into a canonical order."""
    w = list(word)
    changed = True
    while changed:
        changed = False
        for k in range(len(w) - 1):
            a, b = w[k], w[k + 1]
            if abs(abs(a) - abs(b)) >= 2 and abs(a) > abs(b):
                w[k], w[k + 1] = b, a
                changed = True
    return w


def simplify(word: list[int]) -> list[int]:
    prev = None
    w = list(word)
    while w != prev:
        prev = w
        w = free_reduce(commute_sort(w))
    return w


if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:]] or [1, 2, -2, -1, 3, 1, -1]
    print("input     :", args)
    print("simplified:", simplify(args))
