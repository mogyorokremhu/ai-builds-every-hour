"""Unit price comparison: which package is the best deal per unit?"""


def unit_prices(offers: list[tuple[str, float, float]]) -> list[tuple[str, float]]:
    """offers = (name, price, quantity); returns (name, price per unit) cheapest first."""
    if any(q <= 0 for _, _, q in offers):
        raise ValueError("quantity must be positive")
    return sorted(((n, p / q) for n, p, q in offers), key=lambda t: t[1])


if __name__ == "__main__":
    offers = [("small", 1.99, 250), ("medium", 3.49, 500), ("large", 6.50, 1000), ("bulk", 12.0, 2000)]
    ranked = unit_prices(offers)
    for name, u in ranked:
        print(f"{name:>7}: {u * 100:.3f} per 100 units")
    best, worst = ranked[0][1], ranked[-1][1]
    print(f"best saves {(1 - best / worst) * 100:.1f}% vs worst")
    assert ranked[0][0] == "bulk"
    try:
        unit_prices([("x", 1, 0)])
    except ValueError:
        pass
    else:
        raise AssertionError
