"""Three-number dial combination locks: counts, tolerance and a brute-force crack time."""


def combinations(dial: int = 40, tolerance: int = 1, numbers: int = 3) -> int:
    """Effective combinations once each number tolerates +/- tolerance clicks."""
    per_number = max(1, dial // (2 * tolerance + 1))
    return per_number ** numbers


def crack_time_hours(dial: int = 40, tolerance: int = 1, seconds_per_try: float = 10.0) -> float:
    """Worst-case hours to try every effective combination."""
    return combinations(dial, tolerance) * seconds_per_try / 3600


def sequence_valid(combo: tuple[int, ...], dial: int = 40) -> bool:
    """Real dials forbid repeating adjacent numbers close together (within 2 clicks)."""
    return all(0 <= n < dial for n in combo) and all(
        min((a - b) % dial, (b - a) % dial) > 2 for a, b in zip(combo, combo[1:])
    )


if __name__ == "__main__":
    for tol in (0, 1, 2):
        print(f"tolerance {tol}: {combinations(40, tol):>7,} combos, {crack_time_hours(40, tol):6.1f} h")
    print(sequence_valid((10, 25, 3)), sequence_valid((10, 11, 30)))
