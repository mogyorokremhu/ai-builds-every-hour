"""Swing circle: the area a boat sweeps while anchored, and a neighbour-distance check."""
import math


def swing_radius(rode_m: float, depth_m: float, boat_length_m: float) -> float:
    """Horizontal radius covered by the stern (rode projected flat, plus the boat itself)."""
    horizontal = math.sqrt(max(rode_m**2 - depth_m**2, 0.0))
    return horizontal + boat_length_m


def safe_distance(radius_a: float, radius_b: float, margin: float = 1.2) -> float:
    """Minimum anchor-to-anchor spacing for two boats, with a safety margin factor."""
    return (radius_a + radius_b) * margin


def main() -> None:
    r = swing_radius(42, 6, 10)
    print(f"swing radius {r:.1f} m, area {math.pi * r * r:.0f} m^2")
    print(f"keep anchors {safe_distance(r, r):.0f} m from an identical neighbour")


if __name__ == "__main__":
    main()
