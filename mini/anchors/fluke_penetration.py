"""Fluke anchor penetration: depth reached versus soil hardness and drag distance."""


def penetration_depth(fluke_len_m: float, soil_hardness: float, drag_m: float) -> float:
    """Depth grows with drag but is capped at one fluke length; hard soil (0-1) slows it."""
    raw = drag_m * 0.25 * (1 - 0.8 * soil_hardness)
    return min(raw, fluke_len_m)


def main() -> None:
    for name, h in (("soft mud", 0.1), ("sand", 0.5), ("hard clay", 0.9)):
        print(f"{name:10s}: {penetration_depth(0.6, h, 4.0):.2f} m")


if __name__ == "__main__":
    main()
