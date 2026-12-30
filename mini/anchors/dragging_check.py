"""Check whether an anchor is dragging: compare boat position drift against the swing circle."""
import math


def drift(p0: tuple[float, float], p1: tuple[float, float]) -> float:
    """Distance in metres between two GPS fixes in a local metre grid."""
    return math.dist(p0, p1)


def is_dragging(anchor: tuple[float, float], fixes: list[tuple[float, float]], swing_radius: float, margin: float = 1.15) -> bool:
    """True if any fix lies beyond the swing radius times a safety margin."""
    return any(drift(anchor, f) > swing_radius * margin for f in fixes)


def main() -> None:
    anchor = (0.0, 0.0)
    fixes = [(20, 5), (-25, 10), (30, 20), (42, 30)]
    print("dragging:", is_dragging(anchor, fixes, swing_radius=45))


if __name__ == "__main__":
    main()
