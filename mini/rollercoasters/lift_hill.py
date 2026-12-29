"""Lift hill energy: speed at the bottom of a drop and the chain-lift work. Usage: python lift_hill.py [height_m] [mass_kg]"""
import math
import sys

G = 9.81


def bottom_speed(height: float, friction_loss: float = 0.0) -> float:
    """Speed (m/s) after dropping `height` metres, losing a fraction `friction_loss` of the energy."""
    return math.sqrt(2 * G * height * (1 - friction_loss))


def lift_work(mass: float, height: float) -> float:
    """Work (J) the chain lift does raising `mass` kg by `height` m."""
    return mass * G * height


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0
    m = float(sys.argv[2]) if len(sys.argv) > 2 else 4000.0
    for loss in (0.0, 0.1, 0.2):
        v = bottom_speed(h, loss)
        print(f"loss {loss:.0%}: {v:.1f} m/s = {v * 3.6:.0f} km/h")
    print(f"lift work for {m:.0f} kg over {h:.0f} m: {lift_work(m, h) / 1e6:.2f} MJ")
