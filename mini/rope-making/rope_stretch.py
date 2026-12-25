"""Rope stretch under load: elastic elongation as a fraction of rope length."""

# Approximate elongation (% of length) at 10% / 30% of breaking load.
STRETCH_PCT = {
    "manila": (3.0, 8.0),
    "hemp": (3.5, 9.0),
    "nylon": (8.0, 20.0),
    "polyester": (4.0, 10.0),
    "polypropylene": (5.0, 12.0),
}


def stretch_percent(material: str, load_fraction: float) -> float:
    """Linearly interpolate elongation for a load fraction (0.1 to 0.3 of break)."""
    lo, hi = STRETCH_PCT[material]
    t = (load_fraction - 0.1) / 0.2
    return lo + (hi - lo) * t


def stretched_length(material: str, length_m: float, load_fraction: float) -> float:
    """Length in metres once the rope is loaded."""
    return length_m * (1 + stretch_percent(material, load_fraction) / 100)


if __name__ == "__main__":
    for mat in STRETCH_PCT:
        print(f"{mat:14s} 20 m at 20% load -> {stretched_length(mat, 20, 0.2):.2f} m")
