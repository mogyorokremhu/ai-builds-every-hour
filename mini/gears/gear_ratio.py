"""Gear train ratio calculator: output speed and torque for a chain of meshed gears."""
from __future__ import annotations
import sys


def train_ratio(teeth: list[int]) -> float:
    """Overall ratio input:output for gears listed as driver, driven, driver, driven, ...

    Teeth are given in mesh order; idler gears cancel out, so only pairs matter.
    """
    if len(teeth) < 2 or len(teeth) % 2:
        raise ValueError("give an even number of tooth counts (driver, driven pairs)")
    ratio = 1.0
    for driver, driven in zip(teeth[::2], teeth[1::2]):
        ratio *= driven / driver
    return ratio


if __name__ == "__main__":
    t = [int(a) for a in sys.argv[1:]] or [12, 36, 10, 40]
    r = train_ratio(t)
    print(f"teeth {t}: ratio {r:g}:1  (output turns at {1 / r:.4g}x input speed, {r:g}x torque)")
