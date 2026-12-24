"""Cost of a batch of ice cream mix and the cost per scoop."""

PRICES = {"cream": 3.2, "milk": 1.1, "sugar": 1.4, "egg yolk": 0.35, "vanilla": 40.0}  # per kg (yolk: per piece)


def batch_cost(amounts: dict[str, float]) -> float:
    """Sum price * amount (kg, or pieces for egg yolk)."""
    return sum(PRICES[name] * qty for name, qty in amounts.items())


def per_scoop(total: float, litres: float, scoop_ml: float = 60.0, overrun: float = 0.3) -> float:
    """Cost per scoop given finished volume = litres * (1 + overrun)."""
    scoops = litres * 1000 * (1 + overrun) / scoop_ml
    return total / scoops


if __name__ == "__main__":
    mix = {"cream": 0.5, "milk": 0.5, "sugar": 0.15, "egg yolk": 5, "vanilla": 0.005}
    t = batch_cost(mix)
    print(f"batch {t:.2f}, per scoop {per_scoop(t, 1.0):.3f}")
