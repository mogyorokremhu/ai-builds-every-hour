"""Boat swing arc when the wind veers: arc length at the stern for a heading change."""
import math


def stern_arc(rode_reach_m: float, veer_deg: float) -> float:
    """Arc length swept by the boat at the end of its rode for a wind shift of `veer_deg`."""
    if rode_reach_m < 0:
        raise ValueError("reach must be >= 0")
    return rode_reach_m * math.radians(abs(veer_deg))


if __name__ == "__main__":
    for deg in (30, 90, 180):
        print(f"{deg:>3} deg veer at 40 m reach: {stern_arc(40, deg):6.1f} m")
    assert abs(stern_arc(40, 180) - 40 * math.pi) < 1e-9
    assert stern_arc(10, -90) == stern_arc(10, 90)
    print("ok")
