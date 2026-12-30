"""Surface area of a spherical balloon and the fabric needed with a seam allowance."""
import math


def sphere_area(diameter_m: float) -> float:
    return math.pi * diameter_m ** 2


def fabric_needed(diameter_m: float, allowance: float = 0.12) -> float:
    """Fabric area in m^2 including a fractional seam/waste allowance."""
    return sphere_area(diameter_m) * (1 + allowance)


if __name__ == "__main__":
    for d in (1, 2, 5, 10, 15):
        print(f"d={d:4.1f} m  surface={sphere_area(d):7.1f} m2  fabric={fabric_needed(d):7.1f} m2")
