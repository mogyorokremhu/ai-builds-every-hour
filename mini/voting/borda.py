"""Borda count: points by rank position, compared with plurality on the same ballots."""
from collections import Counter

from ballots import CANDIDATES, random_ballots


def borda(ballots):
    """Return {candidate: points}; last place gets 0, first gets n-1."""
    pts = Counter({c: 0 for c in CANDIDATES})
    for b in ballots:
        for i, c in enumerate(b):
            pts[c] += len(b) - 1 - i
    return pts


if __name__ == "__main__":
    bs = random_ballots(25)
    first = Counter(b[0] for b in bs)
    print("Borda:    ", dict(borda(bs).most_common()))
    print("Plurality:", dict(first.most_common()))
