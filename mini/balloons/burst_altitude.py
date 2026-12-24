"""Predict the burst altitude of a sounding balloon.

Usage: python burst_altitude.py [burst_diameter_m] [launch_diameter_m]
Gas expands as ambient pressure drops (isothermal), so diameter grows ~ p^(-1/3).
Pressure follows the barometric formula with a 7.2 km scale height.
"""
import math
import sys

SCALE_HEIGHT = 7200.0
P0 = 101325.0


def pressure(alt_m: float) -> float:
    return P0 * math.exp(-alt_m / SCALE_HEIGHT)


def diameter_at(alt_m: float, launch_d: float) -> float:
    return launch_d * (P0 / pressure(alt_m)) ** (1 / 3)


def burst_altitude(burst_d: float, launch_d: float) -> float:
    return 3 * SCALE_HEIGHT * math.log(burst_d / launch_d)


def main() -> None:
    bd = float(sys.argv[1]) if len(sys.argv) > 1 else 8.0
    ld = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    alt = burst_altitude(bd, ld)
    print(f"burst at about {alt / 1000:.1f} km ({pressure(alt) / 100:.0f} hPa)")
    for km in (0, 10, 20, 30):
        print(f"  {km:>2} km: diameter {diameter_at(km * 1000, ld):.2f} m")


if __name__ == "__main__":
    main()
