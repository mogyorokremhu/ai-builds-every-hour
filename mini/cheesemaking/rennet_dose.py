"""Rennet dose: scale a recipe's rennet to milk volume and rennet strength."""


def dose_ml(milk_l: float, ml_per_10l: float = 2.0, strength: float = 1.0) -> float:
    """Rennet (ml) for milk_l litres. `strength` > 1 means stronger rennet, so less is used."""
    if milk_l <= 0 or strength <= 0:
        raise ValueError("milk and strength must be positive")
    return milk_l / 10 * ml_per_10l / strength


def drops(ml: float) -> int:
    """About 20 drops per ml."""
    return round(ml * 20)


if __name__ == "__main__":
    for litres in (4, 10, 25):
        d = dose_ml(litres)
        print(f"{litres} L milk: {d:.2f} ml (~{drops(d)} drops)")
    assert dose_ml(10) == 2.0 and abs(dose_ml(10, strength=2) - 1.0) < 1e-9
    print("ok")
