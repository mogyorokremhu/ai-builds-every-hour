"""Terminal velocity of a parachutist: v = sqrt(2 m g / (rho Cd A))."""
from math import sqrt

RHO = 1.225  # air density at sea level, kg/m^3
G = 9.81


def terminal_velocity(mass: float, cd: float, area: float, rho: float = RHO) -> float:
    """Speed (m/s) at which drag balances weight."""
    return sqrt(2 * mass * G / (rho * cd * area))


if __name__ == "__main__":
    print(f"freefall (80 kg, Cd 1.0, 0.7 m^2): {terminal_velocity(80, 1.0, 0.7):.1f} m/s")
    print(f"canopy   (80 kg, Cd 0.75, 40 m^2): {terminal_velocity(80, 0.75, 40):.1f} m/s")
