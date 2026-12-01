"""Limiting reagent and theoretical yield from grams of reactants."""
import sys
from molar_mass import molar_mass


def limiting(reactants: dict[str, tuple[float, int]], product: str, p_coef: int):
    """reactants: formula -> (grams, coefficient). Returns (limiting formula, product grams)."""
    extents = {f: g / molar_mass(f) / c for f, (g, c) in reactants.items()}
    lim = min(extents, key=extents.get)
    return lim, extents[lim] * p_coef * molar_mass(product)


if __name__ == "__main__":
    # 2 H2 + O2 -> 2 H2O with 10 g H2 and 50 g O2
    lim, grams = limiting({"H2": (10, 2), "O2": (50, 1)}, "H2O", 2)
    print(f"limiting reagent: {lim}; yield {grams:.2f} g H2O")
