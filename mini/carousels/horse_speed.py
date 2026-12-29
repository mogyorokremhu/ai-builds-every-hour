"""Ground speed and centripetal acceleration of horses at different radii on a carousel."""
import math


def rim_speed(radius: float, rpm: float) -> float:
    """Linear speed (m/s) at a given radius."""
    return 2 * math.pi * radius * rpm / 60


def centripetal(radius: float, rpm: float) -> float:
    """Centripetal acceleration (m/s^2)."""
    w = 2 * math.pi * rpm / 60
    return w * w * radius


if __name__ == "__main__":
    for row, r in (("inner", 2.0), ("middle", 3.0), ("outer", 4.0)):
        print(f"{row:6} r={r} m: {rim_speed(r, 5):.2f} m/s, {centripetal(r, 5) / 9.81:.3f} g")
