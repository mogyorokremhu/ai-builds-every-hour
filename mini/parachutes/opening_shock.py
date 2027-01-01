"""Rough opening shock: deceleration when a canopy inflates from fall speed to sink speed."""

G = 9.81


def opening_g(fall_speed: float, sink_speed: float, inflation_time: float) -> float:
    """Average deceleration in g over the inflation time (s)."""
    return (fall_speed - sink_speed) / inflation_time / G


def inflation_distance(fall_speed: float, sink_speed: float, inflation_time: float) -> float:
    """Height lost while the canopy opens, assuming linear slowing."""
    return (fall_speed + sink_speed) / 2 * inflation_time


if __name__ == "__main__":
    for t in (1.0, 2.0, 3.0):
        print(f"t={t:.0f}s: {opening_g(55, 5, t):.1f} g, drop {inflation_distance(55, 5, t):.0f} m")
