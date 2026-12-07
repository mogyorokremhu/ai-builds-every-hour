"""Cost per batch and per piece for a glaze recipe."""

PRICES = {"silica": 1.1, "feldspar": 1.4, "whiting": 0.9, "kaolin": 1.6, "zinc": 4.2, "iron": 6.0}


def batch_cost(recipe_g: dict, prices: dict = PRICES) -> float:
    """Recipe in grams, prices per kg."""
    return sum(g / 1000 * prices[m] for m, g in recipe_g.items())


def per_piece(batch_g: float, cost: float, glaze_per_piece_g: float = 40) -> float:
    return cost / (batch_g / glaze_per_piece_g)


if __name__ == "__main__":
    r = {"silica": 250, "feldspar": 400, "whiting": 150, "kaolin": 150, "zinc": 50}
    c = batch_cost(r)
    print(f"batch {sum(r.values())} g costs {c:.2f}; per piece {per_piece(sum(r.values()), c):.3f}")
