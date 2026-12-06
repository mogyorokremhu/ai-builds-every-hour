"""Displacement hull speed and Froude number for a sailing boat."""
import math
import sys

G = 9.80665  # m/s^2
KNOT = 0.514444  # m/s


def hull_speed_knots(lwl_m: float) -> float:
    """Classic hull speed: 1.34 * sqrt(LWL in feet) knots."""
    return 1.34 * math.sqrt(lwl_m * 3.28084)


def froude(speed_knots: float, lwl_m: float) -> float:
    """Froude number Fn = v / sqrt(g * L)."""
    return speed_knots * KNOT / math.sqrt(G * lwl_m)


def regime(fn: float) -> str:
    if fn < 0.30:
        return "displacement"
    if fn < 0.40:
        return "hull speed (stern wave trough)"
    if fn < 0.80:
        return "semi-planing"
    return "planing"


def main(argv: list[str]) -> None:
    lengths = [float(a) for a in argv] or [5.0, 8.0, 10.5, 12.0, 15.0]
    print(f"{'LWL m':>7} {'hull kn':>8} {'Fn@hull':>8}")
    for l in lengths:
        hs = hull_speed_knots(l)
        print(f"{l:7.1f} {hs:8.2f} {froude(hs, l):8.3f}  {regime(froude(hs, l))}")


if __name__ == "__main__":
    main(sys.argv[1:])
