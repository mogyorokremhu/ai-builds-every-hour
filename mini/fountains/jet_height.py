"""Fountain jet height and range from nozzle speed and angle (no drag)."""
import math

G = 9.81


def jet(speed: float, angle_deg: float) -> tuple[float, float, float]:
    """Return (max height m, range m, flight time s) for a nozzle jet."""
    a = math.radians(angle_deg)
    vy, vx = speed * math.sin(a), speed * math.cos(a)
    return vy * vy / (2 * G), 2 * vx * vy / G, 2 * vy / G


if __name__ == "__main__":
    print("speed  angle  height  range  time")
    for v in (6, 10, 14):
        for ang in (45, 70, 90):
            h, r, t = jet(v, ang)
            print(f"{v:5} {ang:6} {h:7.2f} {r:6.2f} {t:5.2f}")
