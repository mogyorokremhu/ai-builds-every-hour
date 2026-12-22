"""Wheel rotation rate and traction-motor rpm from speed, wheel size and gear ratio."""
import math


def wheel_rpm(speed_kmh: float, wheel_diameter_m: float) -> float:
    return speed_kmh / 3.6 / (math.pi * wheel_diameter_m) * 60


def motor_rpm(speed_kmh: float, wheel_diameter_m: float, gear_ratio: float) -> float:
    return wheel_rpm(speed_kmh, wheel_diameter_m) * gear_ratio


if __name__ == "__main__":
    print("speed  wheel rpm  motor rpm (d=0.92 m, gear 4.2)")
    for v in (40, 80, 120, 160):
        print(f"{v:>4}  {wheel_rpm(v, 0.92):9.1f}  {motor_rpm(v, 0.92, 4.2):9.0f}")
