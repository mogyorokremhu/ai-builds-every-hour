"""Coombs' method: repeatedly eliminate the candidate ranked LAST by most voters until one has a majority of first places."""
from collections import Counter

from ballots import CANDIDATES, random_ballots


def coombs(ballots):
    alive = set(CANDIDATES)
    while True:
        firsts = Counter(next(c for c in b if c in alive) for b in ballots)
        top, n = firsts.most_common(1)[0]
        if n * 2 > len(ballots) or len(alive) == 1:
            return top
        lasts = Counter([c for c in b if c in alive][-1] for b in ballots)
        out = max(sorted(alive), key=lambda c: lasts[c])
        print(f"eliminate {out} (last on {lasts[out]} ballots)")
        alive.discard(out)


if __name__ == "__main__":
    print("Coombs winner:", coombs(random_ballots(25)))
