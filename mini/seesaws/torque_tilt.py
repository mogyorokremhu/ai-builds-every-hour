"""Angular acceleration of a seesaw with two riders (point masses on a light plank).

Usage: python torque_tilt.py [m_left_kg] [m_right_kg] [arm_m]
"""
import sys

G = 9.81


def angular_acceleration(m_left: float, m_right: float, arm: float) -> float:
    """alpha = g*(mR - mL)*arm / ((mL + mR)*arm^2); positive = right side goes down."""
    return G * (m_right - m_left) / ((m_left + m_right) * arm)


def main() -> None:
    ml = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
    mr = float(sys.argv[2]) if len(sys.argv) > 2 else 35.0
    arm = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
    a = angular_acceleration(ml, mr, arm)
    side = "right" if a > 0 else "left" if a < 0 else "neither"
    print(f"alpha = {abs(a):.2f} rad/s^2, {side} side goes down")


if __name__ == "__main__":
    main()
