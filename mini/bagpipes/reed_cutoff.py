"""Chanter reed strength: the minimum bag pressure at which a reed starts to sound."""


def cutoff_pressure(reed_stiffness: float, opening_mm: float) -> float:
    """Toy model: stiffer reeds and wider openings need more pressure (kPa) to start."""
    return reed_stiffness * opening_mm * 1.2


def classify(p_kpa: float) -> str:
    if p_kpa < 2.0:
        return "easy reed"
    if p_kpa < 3.5:
        return "medium reed"
    return "hard reed"


if __name__ == "__main__":
    for stiff in (0.8, 1.2, 1.8):
        p = cutoff_pressure(stiff, 1.5)
        print(f"stiffness {stiff}: starts at {p:.2f} kPa ({classify(p)})")
