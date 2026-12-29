"""Rode to pay out when the tide will rise: size scope for high water, not the water now."""


def rode_needed(depth_now: float, tide_rise: float, bow_height: float, scope: float) -> float:
    """Rode length (m) for the given scope ratio at the highest expected water level."""
    return (depth_now + tide_rise + bow_height) * scope


def main() -> None:
    for rise in (0.0, 1.5, 3.0, 4.5):
        print(f"rise {rise:3.1f} m: {rode_needed(4.0, rise, 1.0, 5):5.1f} m at 5:1")


if __name__ == "__main__":
    main()
