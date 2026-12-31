"""Chafe: hours until a rode wears through at a fairchock, given wear rate and remaining strand diameter."""


def hours_to_failure(diameter_mm: float, wear_mm_per_hour: float, safe_fraction: float = 0.5) -> float:
    """Hours until the rope has worn to `safe_fraction` of its diameter."""
    if wear_mm_per_hour <= 0:
        return float("inf")
    return diameter_mm * (1 - safe_fraction) / wear_mm_per_hour


def main() -> None:
    for wear in (0.1, 0.3, 0.8):
        print(f"14 mm rode, wear {wear} mm/h: {hours_to_failure(14, wear):6.1f} h to half diameter")


if __name__ == "__main__":
    main()
