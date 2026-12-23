"""Terminal speed of a skier: v = sqrt(2 m g (sin t - mu cos t) / (rho Cd A))."""
import math


def terminal_speed(mass=80.0, slope_deg=20.0, mu=0.05, cda=0.4, rho=1.0) -> float:
    """Speed in m/s; cda is drag area Cd*A in m^2, rho air density at altitude."""
    t = math.radians(slope_deg)
    force = mass * 9.81 * (math.sin(t) - mu * math.cos(t))
    return math.sqrt(2 * max(force, 0) / (rho * cda))


if __name__ == "__main__":
    for tuck, cda in (("upright", 0.6), ("tuck", 0.3)):
        print(f"{tuck:8s} {terminal_speed(cda=cda) * 3.6:5.1f} km/h")
