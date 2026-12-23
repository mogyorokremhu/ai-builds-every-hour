"""Candle burn time: how long a candle lasts. Run: python burn_time.py [height_cm] [rate_g_per_hour]."""
import sys

WAX_DENSITY_G_CM3 = 0.9  # paraffin, approx.


def burn_hours(diameter_cm: float, height_cm: float, rate_g_per_hour: float = 7.0) -> float:
    """Hours until a cylindrical candle burns down, given a typical burn rate."""
    if min(diameter_cm, height_cm, rate_g_per_hour) <= 0:
        raise ValueError("all values must be positive")
    volume = 3.14159265 * (diameter_cm / 2) ** 2 * height_cm
    return volume * WAX_DENSITY_G_CM3 / rate_g_per_hour


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0
    r = float(sys.argv[2]) if len(sys.argv) > 2 else 7.0
    print(f"A 2.2 cm x {h} cm taper at {r} g/h lasts {burn_hours(2.2, h, r):.1f} hours")
