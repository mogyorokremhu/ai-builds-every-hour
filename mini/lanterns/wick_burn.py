"""Estimate lantern burn time from fuel volume and wick width."""


def burn_hours(fuel_ml: float, wick_mm: float, ml_per_hour_per_mm: float = 4.0) -> float:
    """Hours of light: fuel divided by consumption, which scales with wick width."""
    if fuel_ml < 0 or wick_mm <= 0:
        raise ValueError("fuel must be >= 0 and wick > 0")
    return fuel_ml / (wick_mm * ml_per_hour_per_mm)


if __name__ == "__main__":
    for wick in (6, 10, 14):
        print(f"{wick} mm wick, 250 ml: {burn_hours(250, wick):.1f} h")
