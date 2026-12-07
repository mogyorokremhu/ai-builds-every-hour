"""Egg boiling times and pasta water salt, from simple rules of thumb."""

EGG_MIN = {"runny": 6, "jammy": 7, "firm": 9, "hard": 11}


def egg_minutes(doneness: str, fridge_cold: bool = True) -> float:
    return EGG_MIN[doneness] + (0.5 if fridge_cold else 0)


def pasta_salt_g(water_l: float) -> float:
    """About 10 g salt per litre of water."""
    return 10 * water_l


if __name__ == "__main__":
    for d in EGG_MIN:
        print(f"{d:6} egg: {egg_minutes(d)} min")
    print("salt for 3 L water:", pasta_salt_g(3), "g")
