"""Estimate vertical speed of a hot-air balloon from net buoyancy and drag.

Usage: python ascent_rate.py [net_lift_kg] [diameter_m]
Terminal speed where drag = net lift: v = sqrt(2*F / (rho * Cd * A)).
"""
import math
import sys


def terminal_speed(net_lift_kg: float, diameter: float, rho: float = 1.2, cd: float = 0.45) -> float:
    force = abs(net_lift_kg) * 9.81
    area = math.pi * (diameter / 2) ** 2
    v = math.sqrt(2 * force / (rho * cd * area))
    return math.copysign(v, net_lift_kg)


def main() -> None:
    lift = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0
    d = float(sys.argv[2]) if len(sys.argv) > 2 else 17.0
    for k in (-60, -20, 10, lift, 100):
        v = terminal_speed(k, d)
        word = "climb" if v > 0 else "descent"
        print(f"net {k:>6.0f} kg -> {abs(v):.2f} m/s {word} ({abs(v) * 196.85:,.0f} ft/min)")


if __name__ == "__main__":
    main()
