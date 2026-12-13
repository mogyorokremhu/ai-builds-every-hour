"""Whey estimate: how much whey a batch throws off, from milk volume and cheese yield."""


def whey_kg(milk_kg: float, cheese_kg: float) -> float:
    """Whey mass (kg) = milk minus the cheese that was made."""
    if milk_kg <= 0 or cheese_kg < 0 or cheese_kg > milk_kg:
        raise ValueError("need 0 <= cheese <= milk and milk > 0")
    return milk_kg - cheese_kg


def ricotta_kg(whey: float, pct: float = 2.0) -> float:
    """Rough ricotta from whey (about 2% by weight)."""
    return whey * pct / 100


if __name__ == "__main__":
    w = whey_kg(10, 1.0)
    print(f"10 kg milk -> 1 kg cheese leaves {w:.1f} kg whey, ~{ricotta_kg(w):.2f} kg ricotta")
    assert w == 9.0 and abs(ricotta_kg(w) - 0.18) < 1e-9
    print("ok")
