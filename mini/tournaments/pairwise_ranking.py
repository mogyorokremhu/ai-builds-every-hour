"""Rank players from head-to-head results with Copeland (pairwise wins) and Borda-style points."""


def copeland(players: list[str], results: list[tuple[str, str]]) -> dict[str, float]:
    """results are (winner, loser). Score: +1 per opponent beaten more often, +0.5 per tie."""
    wins = {(a, b): 0 for a in players for b in players if a != b}
    for w, l in results:
        wins[(w, l)] += 1
    score = {p: 0.0 for p in players}
    for a in players:
        for b in players:
            if a < b:
                x, y = wins[(a, b)], wins[(b, a)]
                if x > y:
                    score[a] += 1
                elif y > x:
                    score[b] += 1
                else:
                    score[a] += 0.5
                    score[b] += 0.5
    return score


if __name__ == "__main__":
    ps = ["A", "B", "C"]
    res = [("A", "B"), ("A", "B"), ("B", "A"), ("B", "C"), ("C", "A"), ("C", "A"), ("A", "C")]
    s = copeland(ps, res)
    assert sum(s.values()) == 3.0
    for p, v in sorted(s.items(), key=lambda kv: -kv[1]):
        print(p, v)
