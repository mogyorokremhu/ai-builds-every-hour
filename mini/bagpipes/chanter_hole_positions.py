"""Place chanter finger holes from a total length using successive-semitone-like ratios."""


def hole_positions(length_mm: float, holes: int = 8) -> list[float]:
    """Distances from the reed seat, each hole shortening the air column by 2**(-k/12) steps."""
    steps = [0, 2, 4, 5, 7, 9, 11, 12][:holes]
    return [round(length_mm * (1 - 2 ** (-s / 12)) + length_mm * 0.1, 1) for s in steps]


if __name__ == "__main__":
    for i, d in enumerate(hole_positions(380), 1):
        print(f"hole {i}: {d} mm")
