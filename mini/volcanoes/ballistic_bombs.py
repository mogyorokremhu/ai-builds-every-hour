"""Volcanic bomb range with quadratic-free vacuum ballistics and a simple drag-reduction factor."""
import math

G = 9.81


def max_range(v0: float, angle_deg: float = 45.0, drag: float = 0.0) -> float:
    """Range in metres on flat ground; drag in [0,1) shrinks range proportionally."""
    a = math.radians(angle_deg)
    return (1 - drag) * v0 * v0 * math.sin(2 * a) / G


def apex(v0: float, angle_deg: float) -> float:
    a = math.radians(angle_deg)
    return (v0 * math.sin(a)) ** 2 / (2 * G)


def danger_zone(v0: float, drag: float = 0.3) -> float:
    """Radius (m) beyond which a 45-degree bomb is unlikely to land."""
    return max_range(v0, 45.0, drag)


if __name__ == "__main__":
    for v in (50, 100, 200, 300):
        print(f"v0={v:3d} m/s  range={max_range(v):8.0f} m  with drag={danger_zone(v):8.0f} m  apex@70deg={apex(v, 70):7.0f} m")
    assert abs(max_range(100) - 1019.4) < 1
    assert max_range(100, 30) == max_range(100, 60)
