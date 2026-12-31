"""Stall speed of a paper plane: v = sqrt(2 W / (rho S CLmax))."""
from math import sqrt

RHO = 1.225  # kg/m^3, sea-level air


def stall_speed(mass_kg: float, wing_area_m2: float, cl_max: float = 0.8) -> float:
    """Slowest speed (m/s) at which the wing can still carry the weight."""
    return sqrt(2 * mass_kg * 9.81 / (RHO * wing_area_m2 * cl_max))


def main() -> None:
    v = stall_speed(0.005, 0.03)  # 5 g sheet, ~300 cm^2 of wing
    print(f"5 g plane, 300 cm^2 wing: stall at {v:.2f} m/s")
    assert 1.5 < v < 2.5
    assert stall_speed(0.010, 0.03) > v  # heavier planes stall faster
    assert stall_speed(0.005, 0.06) < v  # more wing stalls slower


if __name__ == "__main__":
    main()
