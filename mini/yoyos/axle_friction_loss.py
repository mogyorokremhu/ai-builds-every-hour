"""Energy lost to axle friction during one descent, and the share of the drop it takes.

Usage: python axle_friction_loss.py [mass_kg] [axle_radius_mm] [mu] [drop_m]
"""
import sys

G = 9.81


def friction_loss(mass: float, axle_r: float, mu: float, drop: float, string_r: float = 0.002) -> float:
    """Joules lost: friction torque mu*m*g*axle_r over the angle swept, which is drop / string_r."""
    return mu * mass * G * axle_r * (drop / string_r)


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    m, r_mm, mu, drop = (a + [0.065, 3.0, 0.05, 0.8][len(a):])[:4]
    loss = friction_loss(m, r_mm / 1000, mu, drop)
    total = m * G * drop
    print(f"loss {loss:.4f} J of {total:.4f} J ({100 * loss / total:.1f}%)")


if __name__ == "__main__":
    main()
