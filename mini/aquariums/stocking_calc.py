"""Rule-of-thumb stocking calculator: how many small fish fit a tank."""

LITRES_PER_GALLON = 3.785


def max_fish(litres: float, fish_cm: float, filtration: float = 1.0) -> int:
    """About 1 cm of adult fish per 2 litres, scaled by filtration quality (0.5-1.5)."""
    if litres <= 0 or fish_cm <= 0:
        raise ValueError("tank volume and fish size must be positive")
    return int(litres / 2 * filtration // fish_cm)


if __name__ == "__main__":
    for gal in (10, 20, 55):
        l = gal * LITRES_PER_GALLON
        print(f"{gal} gal ({l:.0f} L): {max_fish(l, 4)} neon-size fish, {max_fish(l, 10)} larger fish")
