"""Air density from temperature, pressure and altitude, and its effect on wind power."""
R_DRY = 287.05  # J/(kg K)


def density(temp_c: float, pressure_pa: float = 101325.0) -> float:
    return pressure_pa / (R_DRY * (temp_c + 273.15))


def pressure_at_altitude(alt_m: float, sea_level_pa: float = 101325.0) -> float:
    """Barometric formula for the standard troposphere."""
    return sea_level_pa * (1 - 2.25577e-5 * alt_m) ** 5.25588


def power_ratio(alt_m: float, temp_c: float) -> float:
    """Power available relative to sea level at 15 C (power is proportional to density)."""
    return density(temp_c, pressure_at_altitude(alt_m)) / density(15.0)


if __name__ == "__main__":
    for alt, t in ((0, 15), (500, 10), (2000, 0), (3000, -5)):
        print(f"{alt:>5} m {t:>3} C: rho {density(t, pressure_at_altitude(alt)):.3f} kg/m3, power x{power_ratio(alt, t):.2f}")
    assert abs(density(15.0) - 1.225) < 0.005
    assert power_ratio(2000, 15) < 1 < power_ratio(0, -10)
    print("ok")
