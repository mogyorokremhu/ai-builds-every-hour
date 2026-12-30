"""Rise time of a blob through the lamp using Stokes drag terminal speed."""
import math

def terminal_speed(radius_m: float, delta_rho: float, viscosity: float = 0.5) -> float:
    """Stokes terminal speed (m/s) of a sphere with density difference delta_rho."""
    return 2 * radius_m ** 2 * 9.81 * delta_rho / (9 * viscosity)

def rise_time(height_m: float, radius_m: float, delta_rho: float, viscosity: float = 0.5) -> float:
    v = terminal_speed(radius_m, delta_rho, viscosity)
    return math.inf if v <= 0 else height_m / v

if __name__ == "__main__":
    print(f"{rise_time(0.25, 0.015, 8.0) / 60:.1f} min for a 3 cm blob over 25 cm")
