"""Wing loading and stall speed of a glider."""
import math

RHO = 1.225  # sea-level air density, kg/m^3


def wing_loading(mass_kg: float, wing_area_m2: float) -> float:
    return mass_kg / wing_area_m2


def stall_speed(mass_kg: float, wing_area_m2: float, cl_max: float = 1.4, rho: float = RHO) -> float:
    """Stall speed in m/s: V = sqrt(2 m g / (rho S CLmax))."""
    return math.sqrt(2 * mass_kg * 9.81 / (rho * wing_area_m2 * cl_max))


if __name__ == "__main__":
    for m in (300, 400, 500):
        print(f"{m} kg on 10 m^2: loading {wing_loading(m, 10):.0f} kg/m^2, stall {stall_speed(m, 10) * 3.6:.0f} km/h")
