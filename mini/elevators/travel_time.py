"""Trapezoidal-speed travel time between floors given accel, jerk-free max speed and floor height."""
from __future__ import annotations


def travel_time(floors: int, floor_h: float = 3.5, vmax: float = 2.5, accel: float = 1.0) -> float:
    d = floors * floor_h
    ramp = vmax**2 / accel  # distance for accel + decel
    if d <= ramp:
        return 2 * (d / accel) ** 0.5
    return 2 * vmax / accel + (d - ramp) / vmax


if __name__ == "__main__":
    for f in (1, 2, 5, 10, 30):
        print(f"{f:2d} floors: {travel_time(f):.1f} s")
