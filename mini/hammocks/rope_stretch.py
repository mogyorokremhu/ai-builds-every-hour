"""Rope elongation under load: dx = L * (F / (E_eff)) with a per-material stretch fraction at working load."""

STRETCH_AT_WORKING = {"nylon": 0.10, "polyester": 0.04, "dyneema": 0.01}


def stretch(length_m: float, material: str, load_fraction: float = 1.0) -> float:
    """Extension in metres at a fraction of working load (assumed linear)."""
    return round(length_m * STRETCH_AT_WORKING[material] * load_fraction, 3)


if __name__ == "__main__":
    for m in STRETCH_AT_WORKING:
        print(m, stretch(3.0, m))
    assert stretch(2.0, "nylon", 0.5) == 0.1
