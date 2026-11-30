"""Projectile with quadratic air drag vs. vacuum, integrated with RK4."""
import math


def simulate(v0=50.0, angle=45.0, k=0.01, g=9.81, dt=0.001):
    """Return (range, apex, flight_time) for drag coefficient k (1/m); k=0 is vacuum."""
    a = math.radians(angle)
    x, y, vx, vy, t, apex = 0.0, 0.0, v0 * math.cos(a), v0 * math.sin(a), 0.0, 0.0

    def f(vx, vy):
        s = math.hypot(vx, vy)
        return -k * s * vx, -g - k * s * vy

    while True:
        k1 = f(vx, vy)
        k2 = f(vx + dt / 2 * k1[0], vy + dt / 2 * k1[1])
        k3 = f(vx + dt / 2 * k2[0], vy + dt / 2 * k2[1])
        k4 = f(vx + dt * k3[0], vy + dt * k3[1])
        nvx = vx + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        nvy = vy + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        nx, ny = x + vx * dt, y + vy * dt
        t += dt
        if ny < 0:
            frac = y / (y - ny)
            return x + (nx - x) * frac, apex, t - dt * (1 - frac)
        x, y, vx, vy = nx, ny, nvx, nvy
        apex = max(apex, y)


if __name__ == "__main__":
    for k in (0.0, 0.005, 0.01, 0.02):
        r, h, t = simulate(k=k)
        print(f"k={k:<6} range={r:7.2f} m  apex={h:6.2f} m  time={t:5.2f} s")
