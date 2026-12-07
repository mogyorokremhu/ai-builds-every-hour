"""Leaf weight needed for a given water volume, by tea style."""
GRAMS_PER_100ML = {"western": 0.8, "gongfu": 3.5, "cold-brew": 1.0, "matcha": 1.0}


def leaf_grams(style: str, water_ml: float) -> float:
    return round(GRAMS_PER_100ML[style] * water_ml / 100, 2)


def main() -> None:
    for style in GRAMS_PER_100ML:
        for ml in (100, 250, 500, 1000):
            print(f"{style:9} {ml:5} ml -> {leaf_grams(style, ml):6.2f} g")
        print()


if __name__ == "__main__":
    main()
