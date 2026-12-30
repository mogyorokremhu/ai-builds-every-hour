"""Blend compost ingredients to hit a target carbon:nitrogen ratio."""
INGREDIENTS = {  # name: (C:N ratio, % nitrogen by dry weight proxy not needed)
    "grass clippings": 19, "kitchen scraps": 15, "coffee grounds": 20,
    "dry leaves": 60, "straw": 80, "cardboard": 350, "sawdust": 400, "manure": 18,
}


def blend_ratio(parts: dict[str, float]) -> float:
    """C:N of a mix where parts are dry-weight units, assuming 1 N unit per CN carbon units."""
    carbon = sum(w * INGREDIENTS[n] / (INGREDIENTS[n] + 1) for n, w in parts.items())
    nitrogen = sum(w / (INGREDIENTS[n] + 1) for n, w in parts.items())
    return carbon / nitrogen


def browns_needed(greens: float, green: str, brown: str, target: float = 30.0) -> float:
    """Dry-weight of brown material to add to `greens` of green so the mix reaches target C:N."""
    g, b = INGREDIENTS[green], INGREDIENTS[brown]
    if not (g < target < b):
        raise ValueError("target must lie between the two ratios")
    lo, hi = 0.0, greens * 1000
    for _ in range(100):
        mid = (lo + hi) / 2
        if blend_ratio({green: greens, brown: mid}) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    for brown in ("dry leaves", "straw", "cardboard"):
        print(f"{brown:>11}: {browns_needed(10, 'grass clippings', brown):6.2f} kg per 10 kg grass")
