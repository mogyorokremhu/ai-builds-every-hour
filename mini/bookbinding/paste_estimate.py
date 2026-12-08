"""Estimate wheat-paste / PVA quantity needed to cover a given board area."""
import sys


def paste_grams(area_cm2: float, g_per_100cm2: float = 1.5, waste: float = 0.25):
    return round(area_cm2 / 100 * g_per_100cm2 * (1 + waste), 1)


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 21
    w = float(sys.argv[2]) if len(sys.argv) > 2 else 14.8
    area = 2 * h * w * 2  # two boards, two faces each
    print(f"~{paste_grams(area)} g of paste for {area:.0f} cm2")
