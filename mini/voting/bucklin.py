"""Bucklin voting: add next-rank votes round by round until someone has a majority."""
from collections import Counter

from ballots import random_ballots


def bucklin(ballots):
    """Return (winner, round reached, tally) -- ties broken by larger tally then name."""
    n = len(ballots)
    tally = Counter()
    for r in range(len(ballots[0])):
        for b in ballots:
            tally[b[r]] += 1
        top = max(tally.values())
        if top > n / 2:
            winner = sorted((c for c in tally if tally[c] == top))[0]
            return winner, r + 1, dict(tally)
    raise RuntimeError("unreachable: all candidates reach every ballot")


if __name__ == "__main__":
    for seed in (1, 2, 3):
        w, r, t = bucklin(random_ballots(25, seed=seed))
        print(f"seed {seed}: {w} wins in round {r}  {t}")
