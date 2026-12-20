"""Spoiler effect: how often does removing a losing candidate change the plurality winner?"""
from collections import Counter

from ballots import CANDIDATES, random_ballots


def plurality_winner(ballots, alive):
    tally = Counter(next(c for c in b if c in alive) for b in ballots)
    return max(alive, key=lambda c: (tally[c], c))


if __name__ == "__main__":
    flips = trials = 0
    for seed in range(200):
        bs = random_ballots(25, seed=seed)
        full = plurality_winner(bs, CANDIDATES)
        for loser in CANDIDATES:
            if loser == full:
                continue
            rest = [c for c in CANDIDATES if c != loser]
            trials += 1
            flips += plurality_winner(bs, rest) != full
    print(f"winner changed in {flips}/{trials} removals ({100 * flips / trials:.1f}%)")
