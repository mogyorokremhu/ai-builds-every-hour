"""Priming sugar needed to bottle-carbonate a batch.

Usage: python priming_sugar.py LITRES TEMP_C VOLUMES_CO2
"""
import sys

# Relative fermentability versus table sugar.
SUGAR_YIELD = {"corn sugar": 0.91, "table sugar": 1.0, "dme": 0.68}  # relative fermentability


def residual_co2(temp_c: float) -> float:
    """Dissolved CO2 volumes left after fermentation at the highest beer temperature."""
    t = temp_c * 9 / 5 + 32
    return 3.0378 - 0.050062 * t + 0.00026555 * t * t


def priming_grams(litres: float, temp_c: float, target: float, sugar: str = "table sugar") -> float:
    """Grams of sugar to add so the beer reaches `target` volumes of CO2."""
    need = max(0.0, target - residual_co2(temp_c))
    # ~4 g of table sugar per litre raises CO2 by roughly 0.8 volumes
    return need * litres * 5.0 / SUGAR_YIELD[sugar]


if __name__ == "__main__":
    l, t, v = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    for s in SUGAR_YIELD:
        print(f"{s}: {priming_grams(l, t, v, s):.0f} g")
