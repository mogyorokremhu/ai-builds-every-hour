"""Reaction ferry: a cable ferry crossing a river using only current, by angling the hull.

A ferry held at angle a to the flow gets cross-river thrust ~ v^2 sin(a)cos(a). We
integrate the crossing and compare angles (45 degrees is fastest in this model)."""
import math


def crossing_time(width: float, flow: float, angle_deg: float, k: float = 0.05, dt: float = 0.05) -> float:
    a = math.radians(angle_deg)
    y = vy = 0.0
    t = 0.0
    while y < width and t < 10000:
        thrust = k * flow * flow * math.sin(a) * math.cos(a)
        vy += (thrust - 0.5 * vy) * dt  # linear drag
        y += vy * dt
        t += dt
    return t


if __name__ == "__main__":
    best = min(range(5, 86, 5), key=lambda a: crossing_time(100, 2.0, a))
    for a in range(10, 81, 10):
        print(f"angle {a:2d} deg: {crossing_time(100, 2.0, a):7.1f} s")
    print("fastest sampled angle:", best, "deg")
    assert best == 45
