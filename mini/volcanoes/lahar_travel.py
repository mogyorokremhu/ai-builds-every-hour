"""Lahar (volcanic mudflow) arrival times along a valley split into slope segments."""


def speed_ms(slope_deg: float, channel_depth_m: float) -> float:
    """Toy speed: faster on steep slopes and in deeper channels, capped at 30 m/s."""
    return min(30.0, 2.0 + 0.6 * slope_deg + 1.5 * channel_depth_m)


def arrival_minutes(segments: list[tuple[float, float, float]]) -> list[float]:
    """segments = (length_km, slope_deg, depth_m); returns cumulative arrival minutes."""
    t, out = 0.0, []
    for length_km, slope, depth in segments:
        t += length_km * 1000 / speed_ms(slope, depth) / 60
        out.append(round(t, 1))
    return out


if __name__ == "__main__":
    valley = [(4, 20, 2), (6, 8, 3), (10, 3, 4), (15, 1, 5)]
    for i, m in enumerate(arrival_minutes(valley), 1):
        print(f"end of segment {i}: {m} min")
    a = arrival_minutes(valley)
    assert a == sorted(a)
    assert speed_ms(60, 20) == 30.0
