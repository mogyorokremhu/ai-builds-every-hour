"""Overturning and sliding safety factors of a simple triangular concrete gravity dam (no uplift)."""
import math

G = 9.81  # m/s^2
RHO_W = 1000.0  # kg/m^3 water
RHO_C = 2400.0  # kg/m^3 concrete


def stability(height: float, base: float, friction: float = 0.7) -> dict:
    """Per metre of dam length. Triangle: vertical upstream face, base `base`, height `height` (m)."""
    weight = 0.5 * base * height * RHO_C * G           # N/m, acts at base/3 from the heel
    thrust = 0.5 * RHO_W * G * height ** 2             # N/m, acts at height/3
    stabilising = weight * (2 * base / 3)              # about the toe
    overturning = thrust * height / 3
    return {
        "weight_kN": weight / 1e3,
        "thrust_kN": thrust / 1e3,
        "overturning_fs": stabilising / overturning,
        "sliding_fs": friction * weight / thrust,
    }


if __name__ == "__main__":
    for h, b in [(20, 15), (20, 20), (50, 40)]:
        r = stability(h, b)
        print(f"H={h} m B={b} m  overturn FS={r['overturning_fs']:.2f}  sliding FS={r['sliding_fs']:.2f}")
