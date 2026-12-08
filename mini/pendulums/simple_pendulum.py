"""Simple pendulum: small-angle period vs. exact period (via AGM) for large amplitudes."""
import math

G = 9.80665


def small_angle_period(length: float, g: float = G) -> float:
    """T = 2*pi*sqrt(L/g)."""
    return 2 * math.pi * math.sqrt(length / g)


def exact_period(length: float, amplitude_deg: float, g: float = G) -> float:
    """Exact period using the arithmetic-geometric mean: T = T0 / AGM(1, cos(theta0/2))."""
    a, b = 1.0, math.cos(math.radians(amplitude_deg) / 2)
    while abs(a - b) > 1e-15:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return small_angle_period(length, g) / a


def length_for_period(period: float, g: float = G) -> float:
    """Length giving the requested small-angle period."""
    return g * (period / (2 * math.pi)) ** 2


if __name__ == "__main__":
    print(f"Seconds pendulum length: {length_for_period(2.0):.4f} m")
    for amp in (5, 15, 30, 60, 90, 120, 150):
        t0, t = small_angle_period(1.0), exact_period(1.0, amp)
        print(f"{amp:>3} deg: exact {t:.4f} s, small-angle error {100 * (t0 - t) / t:6.2f}%")
