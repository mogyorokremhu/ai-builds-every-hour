"""Buchholz tiebreak: sum of opponents' scores, used to split players level on points."""


def buchholz(scores: dict[str, float], opponents: dict[str, list[str]]) -> dict[str, float]:
    return {p: sum(scores[o] for o in opps) for p, opps in opponents.items()}


def rank(scores: dict[str, float], opponents: dict[str, list[str]]) -> list[str]:
    bh = buchholz(scores, opponents)
    return sorted(scores, key=lambda p: (-scores[p], -bh[p], p))


if __name__ == "__main__":
    scores = {"A": 2, "B": 2, "C": 1, "D": 1}
    opp = {"A": ["C", "D"], "B": ["A", "C"], "C": ["A", "B"], "D": ["A", "B"]}
    bh = buchholz(scores, opp)
    assert bh == {"A": 2, "B": 3, "C": 4, "D": 4}
    assert rank(scores, opp) == ["B", "A", "C", "D"]
    print(rank(scores, opp), bh)
