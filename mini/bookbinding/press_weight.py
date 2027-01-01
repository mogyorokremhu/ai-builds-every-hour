"""Pressing weight needed for a book block: target pressure x block area."""


def weight_kg(width_cm: float, height_cm: float, kpa: float = 5.0) -> float:
    """Mass (kg) giving `kpa` kilopascals on a width x height block."""
    area_m2 = width_cm * height_cm / 10_000
    return kpa * 1000 * area_m2 / 9.81


if __name__ == "__main__":
    w = weight_kg(15, 21)
    print(f"A5 block at 5 kPa needs {w:.1f} kg")
    assert 16.0 < w < 16.3
