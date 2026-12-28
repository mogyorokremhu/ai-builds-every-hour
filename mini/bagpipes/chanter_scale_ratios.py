"""Highland chanter scale as frequency ratios against low A, with distance from just intonation."""
import math

JUST = {"low G": 8 / 9, "low A": 1.0, "B": 9 / 8, "C": 5 / 4, "D": 4 / 3, "E": 3 / 2, "F": 5 / 3, "high G": 15 / 8, "high A": 2.0}
# Typical measured Highland pipe scale (cents above low A), rounded.
MEASURED = {"low G": -204, "low A": 0, "B": 204, "C": 355, "D": 498, "E": 702, "F": 853, "high G": 1000, "high A": 1200}


def cents(ratio: float) -> float:
    return 1200 * math.log2(ratio)


def deviations() -> dict[str, float]:
    """Measured cents minus just-intonation cents for each note."""
    return {n: MEASURED[n] - cents(r) for n, r in JUST.items()}


if __name__ == "__main__":
    for n, d in deviations().items():
        print(f"{n:7s} just {cents(JUST[n]):7.1f}  measured {MEASURED[n]:5d}  diff {d:+6.1f} cents")
