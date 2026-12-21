"""Hot-air balloon lift: how much mass an envelope can carry."""
import math

R_AIR = 287.05  # J/(kg*K), specific gas constant of dry air
G = 9.80665


def air_density(pressure_pa: float, temp_c: float) -> float:
    """Dry-air density in kg/m^3."""
    return pressure_pa / (R_AIR * (temp_c + 273.15))


def gross_lift(volume_m3: float, ambient_c: float, envelope_c: float, pressure_pa: float = 101325.0) -> float:
    """Lift in kg: displaced cold air minus the mass of the hot air inside."""
    return volume_m3 * (air_density(pressure_pa, ambient_c) - air_density(pressure_pa, envelope_c))


def sphere_volume(diameter_m: float) -> float:
    return math.pi * diameter_m ** 3 / 6


if __name__ == "__main__":
    v = 2800.0  # a typical 100,000 cubic-foot sport balloon
    for ambient in (0, 10, 20, 30):
        lift = gross_lift(v, ambient, 100)
        print(f"ambient {ambient:>2} C, envelope 100 C: {lift:7.1f} kg gross lift ({lift * G:8.0f} N)")
