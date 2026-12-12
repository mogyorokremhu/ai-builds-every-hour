"""Cheese yield estimator (Van Slyke formula) with a self-check."""

def van_slyke(fat_pct: float, casein_pct: float, moisture_pct: float, milk_kg: float = 1.0, retention: float = 0.93) -> float:
    """Kg of cheese from `milk_kg` milk. Uses the Van Slyke yield formula."""
    if not 0 <= moisture_pct < 100:
        raise ValueError("moisture must be in [0, 100)")
    fat_ret = retention
    cas_ret = 0.96
    solids = fat_ret * fat_pct + (casein_pct - 0.1)
    yield_pct = (solids * 1.09) / (1 - moisture_pct / 100)
    return milk_kg * yield_pct / 100


if __name__ == "__main__":
    cheddar = van_slyke(3.7, 2.5, 37, milk_kg=10)
    print(f"10 kg cow milk -> {cheddar:.2f} kg cheddar")
    assert 0.8 < cheddar < 1.2
    assert van_slyke(3.7, 2.5, 55, 10) > cheddar  # wetter cheese yields more
    print("ok")
