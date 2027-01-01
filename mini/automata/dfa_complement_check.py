"""Verify complement correctness: a word is accepted by D xor by its complement. Run: python dfa_complement_check.py"""
from itertools import product
from dfa import divisible_by


def complement(d):
    states = {s for (s, _) in d.delta}
    return type(d)(d.start, states - d.accepting, d.delta)


if __name__ == "__main__":
    d = divisible_by(3)
    c = complement(d)
    bad = 0
    for n in range(0, 9):
        for w in map("".join, product("01", repeat=n)):
            if d.accepts(w) == c.accepts(w):
                bad += 1
    print("words where D and complement agree (should be 0):", bad)
