"""Flash-chilled iced tea: brew strong over ice so melt dilutes it to target strength."""
import sys


def brew_water(final_ml: float, ice_fraction: float = 0.4) -> tuple[float, float]:
    """Return (hot water ml, ice ml) for a final volume; ice melts fully."""
    ice = final_ml * ice_fraction
    return final_ml - ice, ice


def leaf_grams(final_ml: float, g_per_l: float = 6.0) -> float:
    """Leaf for the *final* volume, so strength holds after dilution."""
    return final_ml / 1000 * g_per_l


if __name__ == "__main__":
    v = float(sys.argv[1]) if len(sys.argv) > 1 else 1000
    hot, ice = brew_water(v)
    print(f"{leaf_grams(v):.1f} g leaf, {hot:.0f} ml hot water, {ice:.0f} ml ice")
