"""Estimate how many pieces fit a kiln shelf and the volume loading efficiency."""
import math


def shelf_capacity(shelf_diam_cm: float, piece_diam_cm: float, gap_cm: float = 1.0) -> int:
    """Circles packed in a hex-ish grid on a round shelf (approximate, conservative)."""
    pitch = piece_diam_cm + gap_cm
    usable = shelf_diam_cm - piece_diam_cm
    if usable < 0:
        return 0
    rows = int(usable / (pitch * math.sqrt(3) / 2)) + 1
    total = 0
    for r in range(rows):
        y = r * pitch * math.sqrt(3) / 2 - usable / 2
        half = math.sqrt(max((usable / 2) ** 2 - y * y, 0))
        total += int(2 * half / pitch) + 1
    return total


def efficiency(n: int, piece_diam_cm: float, shelf_diam_cm: float) -> float:
    return n * (piece_diam_cm / shelf_diam_cm) ** 2


if __name__ == "__main__":
    for d in (6, 8, 10, 15):
        n = shelf_capacity(60, d)
        print(f"{d:>2} cm pieces on 60 cm shelf: {n:3d}  (fill {efficiency(n, d, 60) * 100:.0f}%)")
