"""Lime needed to raise soil pH (rough rule of thumb by soil type)."""

# kg of ground limestone per 10 m^2 to raise pH by 1.0
LIME_PER_UNIT = {"sand": 0.15, "loam": 0.30, "clay": 0.45}


def lime_needed(current: float, target: float, soil: str, area_m2: float) -> float:
    """Kilograms of lime to move pH from current to target (0 if already there)."""
    if soil not in LIME_PER_UNIT:
        raise ValueError(f"unknown soil: {soil}")
    delta = max(0.0, target - current)
    return delta * LIME_PER_UNIT[soil] * area_m2 / 10


if __name__ == "__main__":
    for soil in LIME_PER_UNIT:
        print(f"{soil:5s} pH 5.5 -> 6.5 on 20 m^2: {lime_needed(5.5, 6.5, soil, 20):.2f} kg")
