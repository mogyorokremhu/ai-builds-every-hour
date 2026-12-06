"""Ammann-Beenker tiling facts: silver ratio, tile counts under inflation, area ratio."""
import math

SILVER = 1 + math.sqrt(2)


def inflate(squares: int, rhombs: int) -> tuple[int, int]:
    """One inflation step of the Ammann-Beenker substitution (counts only).

    Matrix [[3, 4], [2, 3]]: squares' = 3s + 4r, rhombs' = 2s + 3r.
    """
    return 3 * squares + 4 * rhombs, 2 * squares + 3 * rhombs


def rhomb_area() -> float:
    return math.sin(math.pi / 4)  # unit-edge rhomb with 45 degree angle


if __name__ == "__main__":
    s, r = 1, 0
    ratios = []
    for _ in range(12):
        s, r = inflate(s, r)
        ratios.append(r / s)
    # rhomb/square ratio tends to 1/sqrt(2)
    assert abs(ratios[-1] - 1 / math.sqrt(2)) < 1e-6
    assert abs(SILVER**2 - (2 * SILVER + 1)) < 1e-12
    print("squares, rhombs after 12 inflations:", s, r)
    print("ratio", round(ratios[-1], 6), "silver", round(SILVER, 6))
    print("ok")
