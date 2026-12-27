"""Work out the cost of a perfume batch from ingredient prices per millilitre."""


def batch_cost(recipe_ml: dict[str, float], price_per_ml: dict[str, float]) -> float:
    """Total cost of a recipe given millilitres of each ingredient."""
    missing = [k for k in recipe_ml if k not in price_per_ml]
    if missing:
        raise KeyError(f"no price for: {', '.join(missing)}")
    return round(sum(ml * price_per_ml[k] for k, ml in recipe_ml.items()), 2)


def cost_per_bottle(total: float, bottles: int) -> float:
    """Cost of each bottle in a batch."""
    if bottles <= 0:
        raise ValueError("need at least one bottle")
    return round(total / bottles, 2)


if __name__ == "__main__":
    recipe = {"bergamot": 3.0, "rose": 1.5, "sandalwood": 1.0, "ethanol": 20.0}
    prices = {"bergamot": 0.9, "rose": 6.5, "sandalwood": 4.0, "ethanol": 0.05}
    total = batch_cost(recipe, prices)
    print(total, cost_per_bottle(total, 5))
