"""Kite wind window: reachable positions as a quarter-sphere, ASCII top view."""
import math


def reachable(x: float, y: float, line: float) -> bool:
    """A point (x downwind, y crosswind) is in the window if within the line radius."""
    return x >= 0 and math.hypot(x, y) <= line


if __name__ == "__main__":
    line = 10
    for x in range(line, -1, -1):
        print("".join("#" if reachable(x, y, line) else "." for y in range(-line, line + 1)))
    print("wind blows from the bottom edge; '#' = reachable positions")
