"""Standard-atmosphere pressure at altitude, plus the altitude for a given pressure."""
import math

P0, T0, L, G, R, M = 101325.0, 288.15, 0.0065, 9.80665, 8.31446, 0.0289644


def pressure_at(alt_m: float) -> float:
    """Pressure in Pa at an altitude below 11 km."""
    return P0 * (1 - L * alt_m / T0) ** (G * M / (R * L))


def altitude_for(p_pa: float) -> float:
    """Inverse of pressure_at."""
    return T0 / L * (1 - (p_pa / P0) ** (R * L / (G * M)))


if __name__ == "__main__":
    for h in (0, 1000, 3000, 5000, 8000):
        p = pressure_at(h)
        print(f"{h:5d} m -> {p/100:7.1f} hPa (back: {altitude_for(p):.0f} m)")
