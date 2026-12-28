"""Rough anchor holding power: efficiency factor x anchor weight x bottom factor."""

BOTTOMS = {"mud": 0.6, "sand": 1.0, "clay": 0.8, "weed": 0.4, "rock": 0.3}


def holding_kg(anchor_kg: float, bottom: str, efficiency: float = 30.0) -> float:
    """Approximate holding force in kg-force; `efficiency` is a holding-power multiplier."""
    return anchor_kg * efficiency * BOTTOMS[bottom]


def main() -> None:
    for bottom in BOTTOMS:
        print(f"10 kg anchor in {bottom:<5}: ~{holding_kg(10, bottom):6.0f} kgf")


if __name__ == "__main__":
    main()
