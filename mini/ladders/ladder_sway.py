"""Natural sway period of a free-standing ladder treated as an inverted-base pendulum."""
import math


def sway_period_s(height_m: float, base_stiffness: float = 0.5) -> float:
    """Approximate sway period: T = 2*pi*sqrt(2h / (3g*k)), k in 0..1 (1 = rigid footing)."""
    return 2 * math.pi * math.sqrt(2 * height_m / (3 * 9.81 * base_stiffness))


if __name__ == "__main__":
    for h in (2, 3, 5):
        print(f"{h} m ladder: sway period {sway_period_s(h):.2f} s (soft footing {sway_period_s(h, 0.2):.2f} s)")
