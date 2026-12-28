"""Time for a marble to descend a ramp: solid sphere rolling (I = 2/5 m r^2) vs frictionless slide."""
from math import sin, radians, sqrt

G = 9.81


def descent_time(length: float, angle_deg: float, rolling: bool) -> float:
    k = 5 / 7 if rolling else 1.0  # acceleration factor
    a = k * G * sin(radians(angle_deg))
    return sqrt(2 * length / a)


if __name__ == "__main__":
    for angle in (5, 15, 30, 45):
        r, s = descent_time(2.0, angle, True), descent_time(2.0, angle, False)
        print(f"{angle:2d} deg: rolling {r:.3f}s  sliding {s:.3f}s  ratio {r / s:.3f}")
