"""Estimate wind speed from how far a windsock is extended."""


def speed_from_angle(angle_deg: float) -> float:
    """Knots from sock angle above hanging (0 = limp, 90 = horizontal); full at ~15 kt."""
    angle = max(0.0, min(90.0, angle_deg))
    return 15.0 * angle / 90.0


def stripes_flat(knots: float, stripes: int = 5) -> int:
    """Number of stripes held out horizontally (each 3 kt)."""
    return min(stripes, int(knots // 3))


if __name__ == "__main__":
    for a in (0, 30, 60, 90):
        print(a, "deg ->", round(speed_from_angle(a), 1), "kt,", stripes_flat(speed_from_angle(a)), "stripes flat")
