"""Gross lift of a sealed envelope at several altitudes (ISA troposphere), standard library only."""
import math

G = 9.80665
R_AIR = 287.05


def isa_density(h: float) -> float:
    """Air density (kg/m^3) at altitude h metres, ISA up to 11 km."""
    t = 288.15 - 0.0065 * h
    p = 101325.0 * (t / 288.15) ** 5.2559
    return p / (R_AIR * t)


def gross_lift_kg(volume: float, h: float, gas_density_sea: float = 0.1785) -> float:
    """Sealed (non-expanding) envelope: gas density scales with pressure/temperature like air."""
    rho_air = isa_density(h)
    rho_gas = gas_density_sea * rho_air / isa_density(0.0)
    return volume * (rho_air - rho_gas)


if __name__ == "__main__":
    for h in range(0, 4001, 1000):
        print(f"{h:5d} m  lift {gross_lift_kg(10000, h):8.0f} kg (helium, 10000 m^3)")
