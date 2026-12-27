"""Where to drill and hang a chime tube: the two nodes of the fundamental mode.

Usage: python node_points.py [length_cm]
"""
import sys

NODE_FRACTION = 0.2242  # free-free first mode: nodes at 22.42% from each end


def nodes(length: float) -> tuple[float, float]:
    """Distances from the left end of the two nodal points."""
    return NODE_FRACTION * length, (1 - NODE_FRACTION) * length


def strike_point(length: float) -> float:
    """Best strike position: the middle antinode."""
    return length / 2


def main() -> None:
    length = float(sys.argv[1]) if len(sys.argv) > 1 else 35.0
    a, b = nodes(length)
    print(f"tube {length} cm: hang at {a:.2f} cm and {b:.2f} cm, strike at {strike_point(length):.2f} cm")
    print(f"gap between suspension points: {b - a:.2f} cm")


if __name__ == "__main__":
    main()
