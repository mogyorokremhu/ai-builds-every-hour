"""Peak force on the finger when the yo-yo is caught: impulse from stopping its downward speed.

Usage: python catch_force.py [mass_kg] [speed_m_s] [stop_ms]
"""
import sys


def average_force(mass: float, speed: float, stop_ms: float) -> float:
    """Newtons, momentum change over the stopping time."""
    return mass * speed / (stop_ms / 1000)


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    m, v, t = (a + [0.065, 3.0, 40][len(a):])[:3]
    f = average_force(m, v, t)
    print(f"average catch force {f:.2f} N ({f / (m * 9.81):.1f}x the yo-yo's weight)")


if __name__ == "__main__":
    main()
