"""Kite lift: L = 0.5 * rho * v^2 * S * CL for a range of wind speeds."""
RHO = 1.225  # air density, kg/m^3


def lift(v: float, area: float, cl: float = 0.8) -> float:
    """Lift force in newtons."""
    return 0.5 * RHO * v * v * area * cl


if __name__ == "__main__":
    area = 0.6
    print(f"kite area {area} m^2, CL 0.8")
    for v in range(2, 15, 2):
        print(f"wind {v:2d} m/s -> lift {lift(v, area):6.2f} N")
