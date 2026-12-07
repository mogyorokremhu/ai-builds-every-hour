"""Desired dough temperature: compute the water temperature to use."""
import sys


def water_temp(target: float, flour: float, room: float, friction: float, starter: float | None = None) -> float:
    """Water temp (C) so the mixed dough hits target.

    Uses the 3-factor method (flour, room, friction) or 4-factor when a
    starter/preferment temperature is given.
    """
    factors = 4 if starter is not None else 3
    total = target * factors
    known = flour + room + friction + (starter or 0)
    return total - known


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    if len(a) not in (4, 5):
        a = [24, 20, 22, 12]  # target, flour, room, friction
        print("usage: dough_temp.py target flour room friction [starter]; using demo values")
    target, flour, room, friction = a[:4]
    starter = a[4] if len(a) == 5 else None
    w = water_temp(target, flour, room, friction, starter)
    print(f"Use water at {w:.1f} C" + (" (too cold: use ice)" if w < 2 else ""))


if __name__ == "__main__":
    main()
