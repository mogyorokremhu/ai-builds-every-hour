"""Schulze method: strongest-path (widest-path) Condorcet completion."""
from ballots import CANDIDATES, random_ballots


def schulze(ballots, candidates=CANDIDATES):
    """Return (ranking, strongest-path matrix) using Floyd-Warshall on pairwise wins."""
    d = {a: {b: 0 for b in candidates} for a in candidates}
    for bal in ballots:
        pos = {c: i for i, c in enumerate(bal)}
        for a in candidates:
            for b in candidates:
                if a != b and pos[a] < pos[b]:
                    d[a][b] += 1
    p = {a: {b: (d[a][b] if d[a][b] > d[b][a] else 0) for b in candidates} for a in candidates}
    for k in candidates:
        for i in candidates:
            if i == k:
                continue
            for j in candidates:
                if j in (i, k):
                    continue
                p[i][j] = max(p[i][j], min(p[i][k], p[k][j]))
    wins = {a: sum(p[a][b] > p[b][a] for b in candidates if b != a) for a in candidates}
    return sorted(candidates, key=lambda c: -wins[c]), p


if __name__ == "__main__":
    for seed in (1, 2, 3):
        order, _ = schulze(random_ballots(25, seed=seed))
        print(f"seed {seed}: " + " > ".join(order))
