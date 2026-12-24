"""Sled runner friction: speed reached on a slope with sliding friction and drag."""
import math


def terminal_speed(mass: float, slope_deg: float, mu: float, cd_a: float, rho: float = 1.2) -> float:
    """Speed (m/s) where gravity along the slope equals friction plus air drag."""
    g, a = 9.81, math.radians(slope_deg)
    net = mass * g * (math.sin(a) - mu * math.cos(a))
    return math.sqrt(2 * net / (rho * cd_a)) if net > 0 else 0.0


def simulate(mass=80.0, slope_deg=12.0, mu=0.05, cd_a=0.4, seconds=30.0, dt=0.1):
    v = x = t = 0.0
    a = math.radians(slope_deg)
    rows = []
    while t < seconds:
        acc = 9.81 * (math.sin(a) - mu * math.cos(a)) - 0.6 * cd_a * v * v / mass
        v = max(0.0, v + acc * dt)
        x += v * dt
        t += dt
        if round(t * 10) % 50 == 0:
            rows.append((round(t), round(v, 2), round(x, 1)))
    return rows


if __name__ == "__main__":
    print("terminal speed:", round(terminal_speed(80, 12, 0.05, 0.4), 2), "m/s")
    for t, v, x in simulate():
        print(f"t={t:2d}s v={v:5.2f} m/s x={x:6.1f} m")
