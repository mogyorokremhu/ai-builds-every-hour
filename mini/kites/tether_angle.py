"""Tether angle: balance lift, drag and weight to find line angle and tension."""
import math


def line_state(lift: float, drag: float, weight: float):
    """Return (tension N, angle above horizontal in degrees)."""
    fx = drag          # horizontal pull on the line
    fy = lift - weight  # vertical pull on the line
    return math.hypot(fx, fy), math.degrees(math.atan2(fy, fx))


if __name__ == "__main__":
    for lift in (1.0, 2.0, 4.0, 8.0):
        drag = lift / 3.5  # lift-to-drag ratio of 3.5
        t, a = line_state(lift, drag, weight=0.5)
        print(f"lift {lift:4.1f} N -> tension {t:5.2f} N, angle {a:5.1f} deg")
