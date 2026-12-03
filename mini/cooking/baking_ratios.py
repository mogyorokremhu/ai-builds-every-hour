"""Classic baker's ratios by weight: give a flour weight, get the rest."""
RATIOS = {
    "bread": {"flour": 5, "water": 3, "salt": 0.1, "yeast": 0.05},
    "pie crust": {"flour": 3, "fat": 2, "water": 1},
    "pound cake": {"flour": 1, "butter": 1, "sugar": 1, "eggs": 1},
    "cookies": {"flour": 3, "fat": 2, "sugar": 1},
    "pancakes": {"flour": 2, "milk": 2, "eggs": 1, "butter": 0.5},
}


def build(kind: str, flour_g: float) -> dict[str, float]:
    r = RATIOS[kind]
    unit = flour_g / r["flour"]
    return {k: round(v * unit, 1) for k, v in r.items()}


if __name__ == "__main__":
    for kind in RATIOS:
        print(kind, build(kind, 500))
