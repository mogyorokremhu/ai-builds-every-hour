"""Fall time of a yo-yo down its string: a = g / (1 + I/(m r^2)) for axle radius r.

Usage: python descent.py [string_m] [axle_radius_mm] [inertia_ratio]
inertia_ratio = I / (m R^2) for body radius R (0.5 solid disc, ~0.9 rim-weighted).
"""
import math
import sys

G = 9.81


def fall_time(length: float, axle_mm: float, body_mm: float, ratio: float) -> float:
    r = axle_mm / 1000.0
    big_r = body_mm / 1000.0
    accel = G / (1.0 + ratio * (big_r / r) ** 2)
    return math.sqrt(2.0 * length / accel)


def main() -> None:
    length = float(sys.argv[1]) if len(sys.argv) > 1 else 0.8
    axle = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
    ratio = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
    print(f"drops {length} m in {fall_time(length, axle, 28.0, ratio):.2f} s")


if __name__ == "__main__":
    main()
