"""Molar mass calculator for simple formulas with parentheses, e.g. Ca(OH)2, C6H12O6."""
import re
import sys

MASSES = {
    "H": 1.008, "He": 4.0026, "Li": 6.94, "Be": 9.0122, "B": 10.81, "C": 12.011,
    "N": 14.007, "O": 15.999, "F": 18.998, "Ne": 20.180, "Na": 22.990, "Mg": 24.305,
    "Al": 26.982, "Si": 28.085, "P": 30.974, "S": 32.06, "Cl": 35.45, "Ar": 39.948,
    "K": 39.098, "Ca": 40.078, "Fe": 55.845, "Cu": 63.546, "Zn": 65.38, "Br": 79.904,
    "Ag": 107.87, "I": 126.90, "Au": 196.97, "Hg": 200.59, "Pb": 207.2,
}
TOKEN = re.compile(r"([A-Z][a-z]?)(\d*)|(\()|\)(\d*)")


def parse(formula: str) -> dict[str, int]:
    """Return element counts for a formula."""
    stack: list[dict[str, int]] = [{}]
    pos = 0
    while pos < len(formula):
        m = TOKEN.match(formula, pos)
        if not m or m.end() == pos:
            raise ValueError(f"bad formula at {pos}: {formula!r}")
        pos = m.end()
        if m.group(1):
            if m.group(1) not in MASSES:
                raise ValueError(f"unknown element {m.group(1)}")
            n = int(m.group(2) or 1)
            stack[-1][m.group(1)] = stack[-1].get(m.group(1), 0) + n
        elif m.group(3):
            stack.append({})
        else:
            if len(stack) < 2:
                raise ValueError("unbalanced parentheses")
            mult = int(m.group(4) or 1)
            top = stack.pop()
            for el, n in top.items():
                stack[-1][el] = stack[-1].get(el, 0) + n * mult
    if len(stack) != 1:
        raise ValueError("unbalanced parentheses")
    return stack[0]


def molar_mass(formula: str) -> float:
    return sum(MASSES[e] * n for e, n in parse(formula).items())


if __name__ == "__main__":
    for f in sys.argv[1:] or ["H2O", "C6H12O6", "Ca(OH)2", "Al2(SO4)3"]:
        print(f"{f:12} {molar_mass(f):9.3f} g/mol  {parse(f)}")
