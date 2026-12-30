"""Launch a skater off a kicker ramp: range and apex from speed and ramp angle."""
import math

G = 9.81


def flight(speed: float, angle_deg: float) -> tuple[float, float]:
    """Return (horizontal range m, apex height m) over level ground."""
    a = math.radians(angle_deg)
    vx, vy = speed * math.cos(a), speed * math.sin(a)
    return vx * 2 * vy / G, vy ** 2 / (2 * G)


if __name__ == "__main__":
    for ang in (15, 25, 35, 45):
        r, h = flight(6.0, ang)
        print(f"{ang:2d} deg: range {r:4.2f} m, apex {h:4.2f} m")
