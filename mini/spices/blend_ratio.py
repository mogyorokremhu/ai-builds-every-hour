"""Scale a spice blend recipe (parts) to a target total weight in grams."""
GARAM_MASALA = {"coriander": 4, "cumin": 3, "black pepper": 2, "cardamom": 2, "cinnamon": 1, "clove": 1, "nutmeg": 1}


def scale(parts: dict[str, float], grams: float) -> dict[str, float]:
    total = sum(parts.values())
    return {k: round(v / total * grams, 1) for k, v in parts.items()}


if __name__ == "__main__":
    for spice, g in scale(GARAM_MASALA, 50).items():
        print(f"{spice:12} {g:5.1f} g")
