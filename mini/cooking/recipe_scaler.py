"""Scale a recipe's ingredient quantities to a new serving count."""
from fractions import Fraction

NICE = [Fraction(n, d) for d in (2, 3, 4, 8) for n in range(0, 4 * d + 1)]


def nice(x: float) -> str:
    """Render a quantity as a friendly mixed fraction (nearest 1/8, 1/3, 1/4)."""
    f = min(NICE, key=lambda c: abs(float(c) - x))
    whole, rem = divmod(f.numerator, f.denominator)
    if rem == 0:
        return str(whole)
    return f"{whole} {rem}/{f.denominator}" if whole else f"{rem}/{f.denominator}"


def scale(recipe: dict[str, tuple[float, str]], old: int, new: int) -> dict[str, str]:
    k = new / old
    return {name: f"{nice(q * k)} {unit}".strip() for name, (q, unit) in recipe.items()}


if __name__ == "__main__":
    pancakes = {"flour": (1.5, "cups"), "milk": (1.25, "cups"), "eggs": (1, ""), "sugar": (3, "tbsp")}
    for n, v in scale(pancakes, 4, 10).items():
        print(f"{n:>6}: {v}")
