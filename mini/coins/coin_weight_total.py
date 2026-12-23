"""Total value and mass of a coin purse given as {denomination: count}."""

MASS_G = {1: 2.5, 5: 5.0, 10: 2.27, 25: 5.67, 50: 11.34, 100: 8.1}  # US cent..dollar coin, grams


def purse_value(purse: dict[int, int]) -> int:
    return sum(d * n for d, n in purse.items())


def purse_mass(purse: dict[int, int]) -> float:
    return sum(MASS_G[d] * n for d, n in purse.items())


def heaviest_per_cent(purse: dict[int, int]) -> int:
    """Denomination that weighs the most per cent of value."""
    return max(purse, key=lambda d: MASS_G[d] / d)


if __name__ == "__main__":
    p = {1: 10, 5: 4, 25: 8}
    assert purse_value(p) == 10 + 20 + 200
    assert abs(purse_mass(p) - (25 + 20 + 45.36)) < 1e-9
    assert heaviest_per_cent(p) == 1
    print("value", purse_value(p), "cents, mass", round(purse_mass(p), 2), "g")
