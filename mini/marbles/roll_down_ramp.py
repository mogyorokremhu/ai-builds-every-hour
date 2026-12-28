"""Marble vs sliding block on a ramp: solid sphere rolls with a = g sin(t) / (1 + 2/5)."""
import math

G = 9.81


def accel(angle_deg: float, rolling: bool) -> float:
    s = G * math.sin(math.radians(angle_deg))
    return s / 1.4 if rolling else s


if __name__ == "__main__":
    length = 2.0
    for ang in (10, 20, 30):
        for rolling in (True, False):
            a = accel(ang, rolling)
            t = math.sqrt(2 * length / a)
            print(f"{ang:2d} deg {'marble' if rolling else 'block ':6s} a={a:5.2f} m/s^2  time over {length} m = {t:.2f} s")
