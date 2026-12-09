"""Snowpack settling: layers compact under overburden (Kojima-style viscous creep).

Usage: python snow_depth_settle.py [days]
"""
import sys


def settle(layers: list[float], days: int, k: float = 0.02, rho0: float = 80.0, rho_max: float = 450.0):
    """layers: initial heights in cm, top first, all at density rho0 (kg/m3). Returns (heights, densities)."""
    h = list(layers)
    mass = [x * rho0 / 100 for x in layers]  # kg/m2 per layer, conserved
    rho = [rho0] * len(h)
    for _ in range(days):
        load = 0.0
        for i in range(len(h)):
            load += mass[i] / 2
            rho[i] = min(rho_max, rho[i] * (1 + k * load / 10 / (1 + rho[i] / 100)))
            load += mass[i] / 2
            h[i] = mass[i] / rho[i] * 100
    return h, rho


if __name__ == '__main__':
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    h0 = [10.0, 15.0, 20.0, 30.0]
    h, rho = settle(h0, days)
    print(f'total depth: {sum(h0):.1f} cm -> {sum(h):.1f} cm after {days} days')
    for i, (a, b) in enumerate(zip(h, rho)):
        print(f'layer {i}: {a:5.1f} cm  density {b:5.1f} kg/m3')
    assert sum(h) < sum(h0) and all(rho[i] <= rho[i + 1] + 1e-9 for i in range(len(rho) - 1)), 'deeper layers must be denser'
