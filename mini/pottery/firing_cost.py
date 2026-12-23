"""Electric kiln firing cost from power, hours and tariff."""


def firing_cost(kw: float, hours: float, price_per_kwh: float, duty: float = 0.7) -> float:
    """Cost of one firing; `duty` is the fraction of time the elements are actually on."""
    return kw * hours * duty * price_per_kwh


def cost_per_piece(total: float, pieces: int) -> float:
    return total / pieces if pieces else 0.0


if __name__ == "__main__":
    c = firing_cost(9.0, 10.0, 0.28)
    print(f"Bisque firing: {c:.2f}; per piece (24): {cost_per_piece(c, 24):.2f}")
