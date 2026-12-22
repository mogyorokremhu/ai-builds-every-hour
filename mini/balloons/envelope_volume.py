"""Hot-air balloon envelope volume from gore count and dimensions (approximation).

Usage: python envelope_volume.py [gores] [height_m] [max_diameter_m]
Models the envelope as a stack of elliptical-profile slices.
"""
import math
import sys


def envelope_volume(height: float, max_diameter: float, steps: int = 200) -> float:
    """Volume (m^3) of a solid of revolution with an elliptical half-profile
    that is widest at 40% of the height."""
    r_max = max_diameter / 2
    peak = 0.4 * height
    dz = height / steps
    vol = 0.0
    for i in range(steps):
        z = (i + 0.5) * dz
        if z <= peak:
            r = r_max * math.sqrt(max(0.0, 1 - ((peak - z) / peak) ** 2))
        else:
            r = r_max * math.sqrt(max(0.0, 1 - ((z - peak) / (height - peak)) ** 2))
        vol += math.pi * r * r * dz
    return vol


def main() -> None:
    gores = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
    d = float(sys.argv[3]) if len(sys.argv) > 3 else 17.0
    v = envelope_volume(h, d)
    print(f"{gores} gores, {h} m tall, {d} m wide -> about {v:,.0f} m^3 ({v * 35.3147:,.0f} cu ft)")
    print(f"Gore width at equator: {math.pi * d / gores:.2f} m")


if __name__ == "__main__":
    main()
