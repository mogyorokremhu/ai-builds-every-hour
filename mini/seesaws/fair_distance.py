"""How far from the pivot should a lighter child sit to balance a heavier one?

Usage: python fair_distance.py [heavy_kg] [light_kg] [heavy_dist_m]
"""
import sys


def light_distance(heavy: float, light: float, heavy_dist: float) -> float:
    return heavy * heavy_dist / light


def main() -> None:
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0
    l = float(sys.argv[2]) if len(sys.argv) > 2 else 25.0
    d = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    print(f"the {l:g} kg child sits {light_distance(h, l, d):.2f} m from the pivot")


if __name__ == "__main__":
    main()
