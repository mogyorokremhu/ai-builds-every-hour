"""Rotor solidity: fraction of the swept disc covered by blades, and its link to tip-speed ratio."""
import math


def solidity(blades: int, chord_m: float, radius_m: float) -> float:
    """Approximate solidity = blade area / swept area (rectangular blades)."""
    return blades * chord_m * radius_m / (math.pi * radius_m ** 2)


def design_tip_speed_ratio(blades: int, cl_over_cd: float = 80.0) -> float:
    """Rule-of-thumb optimum TSR: ~ 4*pi / blades, trimmed for lift/drag quality."""
    base = 4 * math.pi / blades
    return base * (1 - 1 / max(cl_over_cd, 2))


if __name__ == "__main__":
    for n in (2, 3, 6, 12):
        s = solidity(n, 1.2, 20.0)
        print(f"{n:>2} blades: solidity {s:.3f}, design TSR {design_tip_speed_ratio(n):.1f}")
    assert abs(solidity(3, math.pi, 1.0) - 3.0) < 1e-9
    assert design_tip_speed_ratio(2) > design_tip_speed_ratio(6)
    print("ok")
