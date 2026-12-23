"""Estimate leg times from distance, terrain and climb (Naismith-style rule for orienteers)."""

TERRAIN_FACTOR = {"path": 1.0, "open": 1.2, "forest": 1.6, "marsh": 2.2}


def leg_minutes(distance_m: float, climb_m: float = 0, terrain: str = "open", pace_min_per_km: float = 6.0) -> float:
    """Minutes = distance * pace * terrain factor + 1 min per 10 m of climb."""
    if terrain not in TERRAIN_FACTOR:
        raise ValueError(f"unknown terrain {terrain!r}; use one of {sorted(TERRAIN_FACTOR)}")
    return distance_m / 1000 * pace_min_per_km * TERRAIN_FACTOR[terrain] + max(climb_m, 0) / 10


if __name__ == "__main__":
    legs = [(400, 0, "path"), (650, 30, "forest"), (300, 0, "marsh")]
    total = sum(leg_minutes(*leg) for leg in legs)
    print(f"total {total:.1f} min")
    assert abs(leg_minutes(1000, 0, "path") - 6.0) < 1e-9
