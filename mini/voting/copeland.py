"""Copeland method: rank candidates by pairwise wins minus losses."""
from itertools import combinations

BALLOTS = [(4, "ABC"), (3, "BCA"), (2, "CAB"), (2, "CBA")]


def copeland(ballots):
    cands = sorted({c for _, b in ballots for c in b})
    score = {c: 0 for c in cands}
    for a, b in combinations(cands, 2):
        ab = sum(n for n, r in ballots if r.index(a) < r.index(b))
        ba = sum(n for n, r in ballots if r.index(b) < r.index(a))
        if ab > ba:
            score[a] += 1; score[b] -= 1
        elif ba > ab:
            score[b] += 1; score[a] -= 1
    return sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))


if __name__ == "__main__":
    for c, s in copeland(BALLOTS):
        print(c, s)
