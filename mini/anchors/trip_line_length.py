"""Trip line: length and float needed to pull a fouled anchor backwards from its crown."""


def trip_line_length(depth_m: float, tide_rise_m: float = 0.0, slack_m: float = 2.0) -> float:
    """Depth at high water plus slack so the buoy floats on the surface."""
    return depth_m + tide_rise_m + slack_m


def needs_float(length_m: float, depth_m: float) -> bool:
    """A line longer than the depth only reaches the surface with a buoy attached."""
    return length_m > depth_m


def main() -> None:
    for depth, rise in ((4, 0), (6, 2), (10, 3)):
        n = trip_line_length(depth, rise)
        print(f"depth {depth} m, tide +{rise} m: line {n:4.1f} m, float={needs_float(n, depth)}")


if __name__ == "__main__":
    main()
