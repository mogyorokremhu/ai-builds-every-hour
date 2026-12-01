"""Kemeny-Young: the ranking that minimises total disagreements with all ballots (brute force)."""
from itertools import permutations

from ballots import CANDIDATES, random_ballots


def distance(order, ballots):
    """Total pairwise disagreements between `order` and every ballot."""
    total = 0
    for bal in ballots:
        pos = {c: i for i, c in enumerate(bal)}
        for i, a in enumerate(order):
            for b in order[i + 1:]:
                if pos[a] > pos[b]:
                    total += 1
    return total


def kemeny(ballots, candidates=CANDIDATES):
    """Return (best order, its distance)."""
    best = min(permutations(candidates), key=lambda o: distance(o, ballots))
    return list(best), distance(best, ballots)


if __name__ == "__main__":
    for seed in (1, 2, 3):
        order, d = kemeny(random_ballots(25, seed=seed))
        print(f"seed {seed}: {' > '.join(order)}  (distance {d})")
