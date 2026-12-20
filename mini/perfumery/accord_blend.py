"""Blend an accord from drop counts and report the share of each ingredient."""


def shares(drops: dict[str, int]) -> dict[str, float]:
    """Return each ingredient's percentage of the total drops."""
    total = sum(drops.values())
    if total <= 0:
        raise ValueError("need at least one drop")
    return {k: round(100 * v / total, 1) for k, v in drops.items()}


def scale(drops: dict[str, int], factor: float) -> dict[str, int]:
    """Scale a recipe up or down, rounding to whole drops (minimum 1 for used ingredients)."""
    return {k: max(1, round(v * factor)) for k, v in drops.items() if v > 0}


if __name__ == "__main__":
    recipe = {"bergamot": 6, "rose": 4, "sandalwood": 3, "musk": 2}
    print(shares(recipe))
    print(scale(recipe, 2.5))
