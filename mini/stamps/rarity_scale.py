"""Map print run size and survival rate to a catalogue-style rarity grade."""
from __future__ import annotations

GRADES = [(10, "unique"), (100, "extremely rare"), (1_000, "very rare"), (10_000, "scarce"),
          (100_000, "uncommon"), (float("inf"), "common")]


def surviving(printed: int, survival_rate: float) -> int:
    """Estimated copies still in existence."""
    if not 0 <= survival_rate <= 1:
        raise ValueError("survival_rate must be between 0 and 1")
    return round(printed * survival_rate)


def grade(printed: int, survival_rate: float) -> str:
    n = surviving(printed, survival_rate)
    for limit, name in GRADES:
        if n <= limit:
            return name
    raise AssertionError


if __name__ == "__main__":
    for printed, rate in [(5_000_000, 0.4), (300_000, 0.05), (2_000, 0.3), (50, 0.2), (3, 1.0)]:
        print(f"{printed:>9} printed, {rate:4.0%} survive -> {surviving(printed, rate):>8} {grade(printed, rate)}")
    assert grade(3, 1.0) == "unique" and grade(5_000_000, 0.4) == "common"
    assert grade(2_000, 0.3) == "very rare"
    print("ok")
