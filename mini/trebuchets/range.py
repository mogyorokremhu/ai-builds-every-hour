"""Projectile range of a trebuchet release: vacuum ballistics with launch height."""
import math


def flight(v: float, angle_deg: float, h: float = 0.0, g: float = 9.81) -> tuple[float, float]:
    """Return (range, time of flight) for release speed ``v`` at ``angle_deg`` from height ``h``."""
    a = math.radians(angle_deg)
    vx, vy = v * math.cos(a), v * math.sin(a)
    t = (vy + math.sqrt(vy * vy + 2 * g * h)) / g
    return vx * t, t


if __name__ == "__main__":
    for ang in (30, 40, 45, 55):
        r, t = flight(30, ang, 5)
        print(f"{ang:>2} deg: range {r:6.1f} m, time {t:4.2f} s")
