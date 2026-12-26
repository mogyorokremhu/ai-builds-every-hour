"""Gyroscopic precession of a spinning top: Omega = m*g*r / (I*omega)."""
import math

G = 9.81


def precession_rate(mass: float, r_cm: float, inertia: float, spin_rps: float) -> float:
    """Precession angular speed (rad/s) for a fast top; spin in revolutions per second."""
    return mass * G * r_cm / (inertia * 2 * math.pi * spin_rps)


if __name__ == "__main__":
    m, r, inertia = 0.05, 0.03, 2.0e-5  # kg, m, kg*m^2
    for spin in (5, 10, 20, 40):
        om = precession_rate(m, r, inertia, spin)
        print(f"spin {spin:3d} rev/s -> precession {om:6.2f} rad/s, one lap in {2*math.pi/om:5.2f} s")
