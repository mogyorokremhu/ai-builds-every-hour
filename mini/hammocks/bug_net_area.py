"""Bug net fabric area: a cylinder of given length and circumference plus two gathered ends."""
import math


def net_area(length_m: float, circumference_m: float) -> float:
    """Lateral cylinder area plus two end caps approximated as discs."""
    r = circumference_m / (2 * math.pi)
    return round(length_m * circumference_m + 2 * math.pi * r * r, 2)


if __name__ == "__main__":
    print(net_area(3.0, 3.5))
    assert abs(net_area(1.0, 2 * math.pi) - (2 * math.pi + 2 * math.pi)) < 0.01
