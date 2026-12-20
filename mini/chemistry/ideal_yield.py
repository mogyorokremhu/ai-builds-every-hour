"""Percent yield and atom economy for a reaction.

    python ideal_yield.py 8.2 10.0
    python ideal_yield.py --atom-economy "C2H4 + H2O" "C2H6O"
"""
import sys

from molar_mass import molar_mass


def percent_yield(actual_g: float, theoretical_g: float) -> float:
    return 100 * actual_g / theoretical_g


def atom_economy(reactants: str, product: str) -> float:
    """Desired product mass over total reactant mass (coefficients assumed 1)."""
    total = sum(molar_mass(r.strip()) for r in reactants.split("+"))
    return 100 * molar_mass(product) / total


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--atom-economy"] and len(a) == 3:
        print(f"{atom_economy(a[1], a[2]):.1f}%")
    elif len(a) == 2:
        print(f"{percent_yield(float(a[0]), float(a[1])):.1f}%")
    else:
        print(f"{percent_yield(8.2, 10.0):.1f}% / {atom_economy('C2H4 + H2O', 'C2H6O'):.1f}%")
