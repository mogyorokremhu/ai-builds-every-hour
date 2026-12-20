"""Ranked pairs (Tideman): lock in the strongest pairwise majorities that create no cycle."""
from itertools import permutations

from ballots import CANDIDATES, random_ballots


def ranked_pairs(ballots, candidates=CANDIDATES):
    """Return (ranking, locked) for the locked pairwise graph."""
    wins = {(a, b): 0 for a, b in permutations(candidates, 2)}
    for bal in ballots:
        pos = {c: i for i, c in enumerate(bal)}
        for a, b in wins:
            if pos[a] < pos[b]:
                wins[(a, b)] += 1
    pairs = sorted(((wins[(a, b)] - wins[(b, a)], a, b) for a, b in wins if wins[(a, b)] > wins[(b, a)]),
                   key=lambda t: (-t[0], t[1], t[2]))
    locked = []

    def reaches(src, dst):
        stack, seen = [src], set()
        while stack:
            x = stack.pop()
            if x == dst:
                return True
            if x not in seen:
                seen.add(x)
                stack += [d for s, d in locked if s == x]
        return False

    for _, a, b in pairs:
        if not reaches(b, a):
            locked.append((a, b))
    score = {c: sum(1 for s, _ in locked if s == c) for c in candidates}
    return sorted(candidates, key=lambda c: (-score[c], c)), locked


if __name__ == "__main__":
    r, l = ranked_pairs(random_ballots(25))
    print("locked:", l)
    print("ranking:", " > ".join(r))
