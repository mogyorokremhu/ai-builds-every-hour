"""Glaze batch calculator: scale a recipe (percent by weight) to a target dry weight."""

RECIPES = {
    "clear": {"Silica": 25, "Feldspar": 30, "Whiting": 20, "Kaolin": 25},
    "celadon": {"Silica": 28, "Feldspar": 40, "Whiting": 22, "Kaolin": 10},
}


def scale(recipe, grams, colorant=None):
    """Return {material: grams}; colorant is (name, percent over 100)."""
    total = sum(recipe.values())
    out = {k: round(v / total * grams, 1) for k, v in recipe.items()}
    if colorant:
        name, pct = colorant
        out[name] = round(grams * pct / 100, 1)
    return out


def water_needed(grams, specific_gravity=1.45):
    """Approx. ml water for a dipping glaze of given specific gravity."""
    return round(grams * (2.6 - specific_gravity) / (2.6 * (specific_gravity - 1)), 0)


if __name__ == "__main__":
    for name, rec in RECIPES.items():
        batch = scale(rec, 1000, ("Iron oxide", 1.5) if name == "celadon" else None)
        print(name)
        for k, v in batch.items():
            print(f"  {k:<12}{v:>8.1f} g")
        print(f"  water ~{water_needed(1000):.0f} ml")
