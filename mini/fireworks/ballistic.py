"""Ballistic shell physics: apex, flight time and range with and without drag."""
import math

G = 9.81


def ideal(v: float, angle_deg: float) -> dict:
    a = math.radians(angle_deg)
    vy, vx = v * math.sin(a), v * math.cos(a)
    t = 2 * vy / G
    return {"apex": vy * vy / (2 * G), "time": t, "range": vx * t}


def with_drag(v: float, angle_deg: float, k: float = 0.02, dt: float = 0.001) -> dict:
    a = math.radians(angle_deg)
    x = y = 0.0
    vx, vy = v * math.cos(a), v * math.sin(a)
    t = apex = 0.0
    while y >= 0:
        s = math.hypot(vx, vy)
        vx -= k * s * vx * dt
        vy -= (G + k * s * vy) * dt
        x += vx * dt
        y += vy * dt
        t += dt
        apex = max(apex, y)
    return {"apex": apex, "time": t, "range": x}


if __name__ == "__main__":
    i = ideal(60, 80)
    d = with_drag(60, 80)
    assert abs(i["apex"] - 60**2 * math.sin(math.radians(80)) ** 2 / (2 * G)) < 1e-9
    assert d["apex"] < i["apex"] and d["time"] < i["time"]
    print("ideal", i)
    print("drag ", d)
