"""Nanson method: repeatedly eliminate candidates with below-average Borda score."""

BALLOTS = [(4, "ABCD"), (3, "BCDA"), (2, "CDAB"), (2, "DCBA")]


def nanson(ballots):
    cands = list(ballots[0][1])
    while len(cands) > 1:
        score = {c: 0 for c in cands}
        for n, r in ballots:
            order = [c for c in r if c in cands]
            for i, c in enumerate(order):
                score[c] += n * (len(order) - 1 - i)
        avg = sum(score.values()) / len(cands)
        keep = [c for c in cands if score[c] > avg]
        if not keep:
            return sorted(cands)
        print("round:", score, "avg", round(avg, 2))
        cands = keep
    return cands


if __name__ == "__main__":
    print("winner:", nanson(BALLOTS))
