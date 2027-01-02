"""Count how many times an anchor should be reset given drag events from position fixes."""
import math


def drift(fixes: list[tuple[float, float]], origin: tuple[float, float]) -> list[float]:
    """Distance of each (x, y) fix from the drop point."""
    return [math.hypot(x - origin[0], y - origin[1]) for x, y in fixes]


def reset_events(fixes: list[tuple[float, float]], origin: tuple[float, float], radius: float) -> int:
    """Number of separate excursions outside `radius` (each one means re-setting the anchor)."""
    outside = False
    events = 0
    for d in drift(fixes, origin):
        if d > radius and not outside:
            events += 1
        outside = d > radius
    return events


if __name__ == "__main__":
    track = [(0, 0), (10, 0), (40, 0), (12, 0), (5, 5), (50, 10), (60, 10), (3, 3)]
    n = reset_events(track, (0, 0), 30)
    print("reset events:", n)
    assert n == 2
    assert reset_events([], (0, 0), 5) == 0
    print("ok")
