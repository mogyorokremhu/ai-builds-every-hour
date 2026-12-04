"""Detect a Condorcet cycle (paradox) in a set of ranked ballots."""
from itertools import permutations

BALLOTS = [(1, "ABC"), (1, "BCA"), (1, "CAB")]


def beats(ballots, a, b):
    return sum(n for n, r in ballots if r.index(a) < r.index(b)) > sum(
        n for n, r in ballots if r.index(b) < r.index(a))


def find_cycle(ballots):
    cands = sorted(ballots[0][1])
    for p in permutations(cands, 3):
        if beats(ballots, p[0], p[1]) and beats(ballots, p[1], p[2]) and beats(ballots, p[2], p[0]):
            return p
    return None


if __name__ == "__main__":
    c = find_cycle(BALLOTS)
    print("cycle:", " > ".join(c + (c[0],)) if c else "none")
