"""Key and lock wear: how many uses before cut depth erosion makes a key stop working.

Run: python key_wear.py
"""


def uses_until_failure(wear_per_use: float = 0.00002, tolerance: float = 0.05) -> int:
    """Uses before accumulated wear exceeds the per-pin tolerance (mm)."""
    if wear_per_use <= 0:
        raise ValueError("wear_per_use must be positive")
    return int(tolerance / wear_per_use)


def years_of_service(uses_per_day: float, **kw) -> float:
    return uses_until_failure(**kw) / (uses_per_day * 365)


if __name__ == "__main__":
    for uses in (2, 6, 20):
        print(f"{uses:>3} uses/day -> {years_of_service(uses):.1f} years")
