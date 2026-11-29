"""Kitchen volume/weight converter (US customary and metric)."""

ML = {"tsp": 4.92892, "tbsp": 14.7868, "floz": 29.5735, "cup": 236.588,
      "pint": 473.176, "quart": 946.353, "l": 1000.0, "ml": 1.0}
DENSITY_G_PER_ML = {"water": 1.0, "flour": 0.53, "sugar": 0.85, "butter": 0.911, "honey": 1.42}


def volume(value: float, src: str, dst: str) -> float:
    return value * ML[src] / ML[dst]


def to_grams(value: float, unit: str, ingredient: str) -> float:
    return value * ML[unit] * DENSITY_G_PER_ML[ingredient]


if __name__ == "__main__":
    print(f"1 cup = {volume(1, 'cup', 'ml'):.1f} ml")
    print(f"3 tsp = {volume(3, 'tsp', 'tbsp'):.2f} tbsp")
    for ing in ("flour", "sugar", "butter", "honey"):
        print(f"1 cup {ing} ~ {to_grams(1, 'cup', ing):.0f} g")
