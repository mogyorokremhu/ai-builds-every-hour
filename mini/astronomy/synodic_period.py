"""Synodic period of two bodies orbiting the same star, and conjunction spacing."""

PERIODS_DAYS = {  # sidereal orbital periods
    "Mercury": 87.969, "Venus": 224.701, "Earth": 365.256, "Mars": 686.980,
    "Jupiter": 4332.589, "Saturn": 10759.22, "Uranus": 30688.5, "Neptune": 60182.0,
}


def synodic(p1: float, p2: float) -> float:
    """Days between successive alignments (same geometry as seen from the star)."""
    if p1 == p2:
        raise ValueError("equal periods never realign")
    return abs(p1 * p2 / (p1 - p2))


if __name__ == "__main__":
    assert abs(synodic(PERIODS_DAYS["Venus"], PERIODS_DAYS["Earth"]) - 583.9) < 0.5
    assert abs(synodic(PERIODS_DAYS["Mars"], PERIODS_DAYS["Earth"]) - 779.9) < 0.5
    for name, p in PERIODS_DAYS.items():
        if name != "Earth":
            s = synodic(p, PERIODS_DAYS["Earth"])
            print(f"{name:8} {s:9.1f} d  ({s / 365.256:5.2f} yr)")
