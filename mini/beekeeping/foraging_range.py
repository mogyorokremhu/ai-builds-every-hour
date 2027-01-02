"""Forager coverage: area of the circle around the hive for a given flight radius."""
import math


def area_km2(radius_km: float) -> float:
    return math.pi * radius_km ** 2


def hives_supported(radius_km: float, hives_per_km2: float = 5.0) -> int:
    return int(area_km2(radius_km) * hives_per_km2)


def main() -> None:
    for r in (1.0, 2.0, 3.0, 5.0):
        print(f"radius {r:.1f} km: {area_km2(r):6.1f} km2, supports ~{hives_supported(r)} hives")


if __name__ == "__main__":
    main()
