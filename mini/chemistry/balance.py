"""Balance chemical equations with exact rational Gaussian elimination.

    python balance.py "Fe + O2 -> Fe2O3"
"""
import sys
from fractions import Fraction
from math import lcm

from molar_mass import parse


def balance(equation: str) -> str:
    left, right = equation.split("->")
    sides = [[s.strip() for s in part.split("+")] for part in (left, right)]
    species = sides[0] + sides[1]
    counts = [parse(s) for s in species]
    elements = sorted({e for c in counts for e in c})
    # matrix rows = elements, columns = species (products negative)
    nl = len(sides[0])
    rows = [[Fraction(c.get(e, 0) * (1 if i < nl else -1)) for i, c in enumerate(counts)] for e in elements]
    ncols = len(species)
    pivots: list[int] = []
    r = 0
    for col in range(ncols):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        rows[r] = [x / rows[r][col] for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        pivots.append(col)
        r += 1
    free = [c for c in range(ncols) if c not in pivots]
    if len(free) != 1:
        raise ValueError("equation has no unique balancing")
    sol = [Fraction(0)] * ncols
    sol[free[0]] = Fraction(1)
    for i, p in enumerate(pivots):
        sol[p] = -rows[i][free[0]]
    mult = lcm(*(x.denominator for x in sol))
    coef = [int(x * mult) for x in sol]
    if any(c <= 0 for c in coef):
        raise ValueError("no positive solution")
    fmt = lambda cs, sp: " + ".join((str(c) if c != 1 else "") + s for c, s in zip(cs, sp))
    return fmt(coef[:nl], species[:nl]) + " -> " + fmt(coef[nl:], species[nl:])


if __name__ == "__main__":
    eqs = sys.argv[1:] or ["H2 + O2 -> H2O", "Fe + O2 -> Fe2O3", "C3H8 + O2 -> CO2 + H2O",
                           "Al + H2SO4 -> Al2(SO4)3 + H2"]
    for e in eqs:
        print(balance(e))
