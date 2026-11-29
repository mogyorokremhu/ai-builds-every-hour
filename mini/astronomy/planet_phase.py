"""Synodic periods and conjunction timing between planets (standard library only)."""

PERIODS_DAYS = {
    "Mercury": 87.969, "Venus": 224.701, "Earth": 365.256, "Mars": 686.980,
    "Jupiter": 4332.59, "Saturn": 10759.22, "Uranus": 30688.5, "Neptune": 60182.0,
}


def synodic(p1: float, p2: float) -> float:
    """Days between successive alignments of two bodies with periods p1, p2."""
    return abs(1 / (1 / p1 - 1 / p2))


if __name__ == "__main__":
    names = list(PERIODS_DAYS)
    print("Synodic periods relative to Earth (days):")
    for n in names:
        if n != "Earth":
            print(f"  {n:8s} {synodic(PERIODS_DAYS[n], PERIODS_DAYS['Earth']):9.1f}")
    assert abs(synodic(PERIODS_DAYS["Mars"], PERIODS_DAYS["Earth"]) - 779.9) < 1
