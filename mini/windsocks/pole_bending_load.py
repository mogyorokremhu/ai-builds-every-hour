"""Bending moment at the base of a windsock pole from sock drag."""
import math


def base_moment(speed_ms: float, sock_diameter_m: float, pole_height_m: float, cd: float = 0.5) -> float:
    """Drag force = 0.5 * rho * v^2 * Cd * A, applied at the pole top (N*m)."""
    area = math.pi * (sock_diameter_m / 2) ** 2
    force = 0.5 * 1.225 * speed_ms**2 * cd * area
    return force * pole_height_m


if __name__ == "__main__":
    for v in (5, 15, 30):
        print(f"{v} m/s ->", round(base_moment(v, 0.45, 6.0), 1), "N*m")
