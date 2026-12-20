"""Mass percent composition and empirical formula from percentages.

    python percent_composition.py H2O
    python percent_composition.py --empirical C=40.0 H=6.7 O=53.3
"""
import sys

from molar_mass import MASSES, parse


def _mass(sym: str) -> float:
    return float(MASSES[sym])


def composition(formula: str) -> dict[str, float]:
    counts = parse(formula)
    total = sum(_mass(s) * n for s, n in counts.items())
    return {s: 100 * _mass(s) * n / total for s, n in counts.items()}


def empirical(percents: dict[str, float]) -> dict[str, int]:
    moles = {s: p / _mass(s) for s, p in percents.items()}
    low = min(moles.values())
    ratios = {s: m / low for s, m in moles.items()}
    for mult in range(1, 9):
        if all(abs(r * mult - round(r * mult)) < 0.1 for r in ratios.values()):
            return {s: round(r * mult) for s, r in ratios.items()}
    return {s: round(r) for s, r in ratios.items()}


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--empirical"]:
        p = {k: float(v) for k, v in (x.split("=") for x in a[1:])}
        print("".join(f"{s}{n if n > 1 else ''}" for s, n in empirical(p).items()))
    else:
        for s, p in composition(a[0] if a else "H2O").items():
            print(f"{s}: {p:.2f}%")
