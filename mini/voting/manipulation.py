"""Strategic voting check: can one voter change the plurality winner by lying about their ranking?"""
from collections import Counter
from itertools import permutations

from ballots import CANDIDATES, random_ballots


def plurality_winner(ballots):
    firsts = Counter(b[0] for b in ballots)
    return max(sorted(CANDIDATES), key=lambda c: firsts[c])


if __name__ == "__main__":
    bs = random_ballots(25)
    base = plurality_winner(bs)
    print("honest winner:", base)
    found = 0
    for i, honest in enumerate(bs):
        for lie in permutations(CANDIDATES):
            w = plurality_winner(bs[:i] + [list(lie)] + bs[i + 1:])
            if w != base and CANDIDATES.index(w) is not None and honest.index(w) < honest.index(base):
                print(f"voter {i} ({' > '.join(honest)}) lies -> {w} wins (preferred over {base})")
                found += 1
                break
    print("manipulating voters:", found)
