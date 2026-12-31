"""Crosswind and headwind components for a runway."""
import math


def components(wind_dir: float, wind_kt: float, runway_heading: float) -> tuple[float, float]:
    """Return (headwind, crosswind) in knots; crosswind positive from the right."""
    a = math.radians(wind_dir - runway_heading)
    return wind_kt * math.cos(a), wind_kt * math.sin(a)


if __name__ == "__main__":
    head, cross = components(300, 20, 270)
    print(f"headwind {head:.1f} kt, crosswind {cross:.1f} kt")
