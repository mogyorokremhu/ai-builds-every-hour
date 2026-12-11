"""Power extracted by a wind turbine and the Betz limit."""
import math

AIR_DENSITY = 1.225  # kg/m^3 at sea level, 15 C


def wind_power(radius_m: float, wind_ms: float, cp: float = 0.4, rho: float = AIR_DENSITY) -> float:
    """Electrical-side power in watts: 0.5 * rho * A * v^3 * Cp."""
    return 0.5 * rho * math.pi * radius_m ** 2 * wind_ms ** 3 * cp


def power_coefficient(a: float) -> float:
    """Cp for axial induction factor a: 4a(1-a)^2. Peaks at a = 1/3."""
    return 4 * a * (1 - a) ** 2


if __name__ == "__main__":
    best = max((power_coefficient(i / 1000), i / 1000) for i in range(501))
    print(f"Betz limit: Cp={best[0]:.4f} at a={best[1]:.3f} (16/27={16/27:.4f})")
    print(f"40 m blades, 10 m/s wind, Cp=0.4: {wind_power(40, 10) / 1e6:.2f} MW")
