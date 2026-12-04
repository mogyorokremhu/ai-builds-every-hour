"""Rank/unrank deck orderings with the factorial number system (Lehmer code)."""
from math import factorial
import random


def rank(perm):
    """Index of a permutation of 0..n-1 in lexicographic order."""
    n, r = len(perm), 0
    rest = sorted(perm)
    for i, x in enumerate(perm):
        j = rest.index(x)
        r += j * factorial(n - 1 - i)
        rest.pop(j)
    return r


def unrank(r, n):
    rest, out = list(range(n)), []
    for i in range(n):
        f = factorial(n - 1 - i)
        out.append(rest.pop(r // f))
        r %= f
    return out


if __name__ == "__main__":
    assert rank(list(range(52))) == 0
    assert rank(list(range(51, -1, -1))) == factorial(52) - 1
    deck = list(range(52))
    random.shuffle(deck)
    r = rank(deck)
    assert unrank(r, 52) == deck
    print("52! =", factorial(52))
    print("random deck rank:", r)
    print("bits needed to name any deck:", (factorial(52) - 1).bit_length())
