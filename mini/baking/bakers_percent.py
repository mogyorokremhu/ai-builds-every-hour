"""Baker's percentages: scale a formula to a target dough weight."""
import sys

# Percentages are relative to total flour weight (flour = 100%).
FORMULAS = {
    "country-loaf": {"flour": 100, "water": 72, "salt": 2, "starter": 20},
    "baguette": {"flour": 100, "water": 70, "salt": 2, "yeast": 0.3},
    "ciabatta": {"flour": 100, "water": 80, "salt": 2, "yeast": 0.4, "olive oil": 3},
}


def scale(formula: dict[str, float], dough_weight: float) -> dict[str, float]:
    """Return ingredient grams so the total equals dough_weight."""
    total_pct = sum(formula.values())
    flour = dough_weight * 100 / total_pct
    return {k: round(flour * v / 100, 1) for k, v in formula.items()}


def hydration(formula: dict[str, float]) -> float:
    """Hydration = water / flour (starter counted as 1:1 flour/water here)."""
    return formula.get("water", 0) / formula["flour"] * 100


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "country-loaf"
    weight = float(sys.argv[2]) if len(sys.argv) > 2 else 900
    f = FORMULAS[name]
    print(f"{name}: {weight:g} g dough, hydration {hydration(f):.0f}%")
    for k, g in scale(f, weight).items():
        print(f"  {k:<10} {g:>7.1f} g")


if __name__ == "__main__":
    main()
