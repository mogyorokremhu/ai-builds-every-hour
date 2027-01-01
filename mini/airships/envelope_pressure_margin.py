"""Margin between internal overpressure and the dynamic pressure that dents the nose."""


def margin_pa(overpressure_pa: float, speed_ms: float, rho: float = 1.225) -> float:
    """Overpressure minus stagnation pressure (0.5*rho*v^2); negative means the nose dimples."""
    return overpressure_pa - 0.5 * rho * speed_ms ** 2


def max_speed(overpressure_pa: float, rho: float = 1.225) -> float:
    """Speed (m/s) at which the margin reaches zero."""
    return (2 * overpressure_pa / rho) ** 0.5


if __name__ == "__main__":
    print(f"200 Pa holds up to {max_speed(200):.1f} m/s")
    assert abs(margin_pa(200, max_speed(200))) < 1e-9
