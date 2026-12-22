"""Marionette arm: two-link inverse kinematics from a hand position, printed as ASCII angles."""
import math


def two_link(x: float, y: float, upper: float = 1.0, lower: float = 1.0):
    """Return (shoulder, elbow) angles in degrees reaching (x, y), or None if out of reach."""
    d2 = x * x + y * y
    c = (d2 - upper**2 - lower**2) / (2 * upper * lower)
    if abs(c) > 1:
        return None
    elbow = math.acos(c)
    shoulder = math.atan2(y, x) - math.atan2(lower * math.sin(elbow), upper + lower * math.cos(elbow))
    return math.degrees(shoulder), math.degrees(elbow)


if __name__ == "__main__":
    for target in [(1.0, 1.0), (1.5, 0.5), (0.0, 1.2), (3.0, 0.0)]:
        r = two_link(*target)
        print(target, "unreachable" if r is None else "shoulder=%.1f elbow=%.1f" % r)
