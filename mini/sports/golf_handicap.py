"""Golf handicap index (simplified WHS): average of best 8 of last 20 differentials."""


def differential(score: int, rating: float, slope: int) -> float:
    return round((score - rating) * 113 / slope, 1)


def index(diffs: list[float]) -> float:
    recent = diffs[-20:]
    k = max(1, round(len(recent) * 8 / 20))
    best = sorted(recent)[:k]
    return round(sum(best) / len(best), 1)


def main() -> None:
    rounds = [(88, 71.2, 125), (92, 70.5, 130), (85, 71.2, 125), (90, 72.0, 128),
              (87, 70.5, 130), (84, 71.2, 125), (91, 72.0, 128), (86, 70.5, 130)]
    diffs = [differential(*r) for r in rounds]
    print("differentials:", diffs)
    print("handicap index:", index(diffs))
    assert differential(80, 72, 113) == 8.0


if __name__ == "__main__":
    main()
