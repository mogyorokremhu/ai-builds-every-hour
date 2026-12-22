"""Rack and pinion: linear travel per pinion turn and required torque."""
from __future__ import annotations
import math


def travel_per_rev(module: float, teeth: int) -> float:
    """Rack travel (mm) for one full pinion revolution = pi * module * teeth."""
    return math.pi * module * teeth


def rack_force(torque_nm: float, module: float, teeth: int) -> float:
    """Force (N) at the rack from pinion torque (N*m)."""
    pitch_radius_m = module * teeth / 2 / 1000
    return torque_nm / pitch_radius_m


def pinion_speed(rack_speed_mm_s: float, module: float, teeth: int) -> float:
    """Pinion rpm needed to move the rack at a given speed."""
    return rack_speed_mm_s / travel_per_rev(module, teeth) * 60


if __name__ == "__main__":
    m, z = 2.0, 20
    print(f"travel/rev: {travel_per_rev(m, z):.1f} mm")
    print(f"10 N*m -> {rack_force(10, m, z):.0f} N")
    print(f"100 mm/s needs {pinion_speed(100, m, z):.1f} rpm")
