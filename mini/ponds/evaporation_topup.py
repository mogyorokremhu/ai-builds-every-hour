"""Estimate weekly water loss from evaporation and how much to top up."""


def evaporation_mm_per_day(temp_c: float, wind_ms: float, humidity_pct: float) -> float:
    """Crude open-water estimate, clamped at zero."""
    e = 0.1 * max(temp_c, 0) * (1 + 0.3 * wind_ms) * (1 - humidity_pct / 100) + 0.3
    return max(e, 0.0)


def weekly_topup_litres(surface_m2: float, temp_c: float, wind_ms: float, humidity_pct: float) -> float:
    return evaporation_mm_per_day(temp_c, wind_ms, humidity_pct) * 7 * surface_m2  # 1 mm over 1 m2 = 1 L


if __name__ == "__main__":
    for label, t, w, h in [("cool damp", 10, 1, 85), ("warm", 22, 2, 60), ("hot dry", 32, 3, 30)]:
        print(f"{label}: {weekly_topup_litres(6, t, w, h):.0f} L/week for a 6 m2 pond")
