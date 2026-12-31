"""Gaps between neighbouring chanter finger holes, from semitone-ratio hole positions."""


def hole_positions(length_mm: float = 330.0, ratios=(1.0, 1.125, 1.25, 1.333, 1.5, 1.667, 1.875, 2.0)) -> list[float]:
    """Toy positions (mm from the bottom) where the air column is length/ratio."""
    return [length_mm / r for r in ratios]


def gaps(positions: list[float]) -> list[float]:
    """Distance between consecutive holes, ordered from the lowest hole up."""
    ordered = sorted(positions)
    return [b - a for a, b in zip(ordered, ordered[1:])]


if __name__ == "__main__":
    pos = hole_positions()
    for i, g in enumerate(gaps(pos), 1):
        print(f"gap {i}: {g:6.1f} mm")
