"""Sugar syrup recipes (by weight) for spring 1:1 and autumn 2:1 feeding."""
import sys

RATIOS = {"spring": 1.0, "autumn": 2.0}  # sugar : water by weight


def recipe(season: str, litres_water: float) -> tuple[float, float]:
    """Return (kg sugar, litres syrup yield approx)."""
    sugar = RATIOS[season] * litres_water
    syrup = litres_water + sugar * 0.63  # sugar adds about 0.63 L per kg dissolved
    return round(sugar, 2), round(syrup, 2)


if __name__ == "__main__":
    season = sys.argv[1] if len(sys.argv) > 1 else "autumn"
    water = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    s, y = recipe(season, water)
    print(f"{season}: {water} L water + {s} kg sugar -> about {y} L syrup")
