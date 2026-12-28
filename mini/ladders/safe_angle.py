"""Safe placement of a leaning ladder: the 4-to-1 rule and slip check."""
import math


def setback(height: float) -> float:
    """4-to-1 rule: base distance from wall for a given reach height."""
    return height / 4


def ladder_length(height: float) -> float:
    return math.hypot(height, setback(height))


def angle_deg(length: float, base: float) -> float:
    return math.degrees(math.acos(base / length))


def min_friction(angle: float) -> float:
    """Minimum floor friction coefficient to avoid slipping (frictionless wall)."""
    return 1 / (2 * math.tan(math.radians(angle)))


if __name__ == "__main__":
    for h in (3, 4, 5, 6):
        L = ladder_length(h)
        a = angle_deg(L, setback(h))
        print(f"reach {h} m: length {L:.2f} m, angle {a:.1f} deg, mu >= {min_friction(a):.2f}")
