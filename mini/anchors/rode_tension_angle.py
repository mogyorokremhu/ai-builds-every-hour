"""Rode angle at the bow: how steep the rode sits for a given scope and bow height."""
import math


def rode_angle_deg(scope: float, bow_height_m: float = 1.0, depth_m: float = 5.0) -> float:
    """Angle of a straight rode above horizontal for scope (rode length / total depth)."""
    total = depth_m + bow_height_m
    rode = scope * total
    return math.degrees(math.asin(min(total / rode, 1.0)))


def main() -> None:
    for scope in (3, 5, 7, 10):
        print(f"scope {scope:>2}:1 -> rode angle {rode_angle_deg(scope):5.1f} deg")
    assert rode_angle_deg(5) > rode_angle_deg(7)


if __name__ == "__main__":
    main()
