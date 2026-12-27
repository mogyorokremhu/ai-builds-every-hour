"""Pulley drive train speed ratios.  Usage: python speed_ratio_train.py [rpm] [d_drive d_driven ...]"""
from __future__ import annotations
import sys


def train_rpm(input_rpm: float, stages: list[tuple[float, float]], slip: float = 0.0) -> float:
    """Output rpm through (driver_dia, driven_dia) stages with fractional belt slip per stage."""
    rpm = input_rpm
    for driver, driven in stages:
        rpm = rpm * driver / driven * (1 - slip)
    return rpm


def overall_ratio(stages: list[tuple[float, float]]) -> float:
    r = 1.0
    for driver, driven in stages:
        r *= driven / driver
    return r


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]] or [1750, 80, 240, 60, 180]
    stages = [(a[i], a[i + 1]) for i in range(1, len(a) - 1, 2)]
    print(f"reduction {overall_ratio(stages):.2f}:1")
    print(f"output {train_rpm(a[0], stages):.1f} rpm ({train_rpm(a[0], stages, 0.02):.1f} with 2% slip/stage)")
