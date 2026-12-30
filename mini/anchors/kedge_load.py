"""Load on a kedge anchor's rode when pulling off versus holding, with simple wind load."""


def wind_load_n(area_m2: float, wind_ms: float, cd: float = 1.1) -> float:
    """Wind force on the hull and rigging: 0.5 * rho * Cd * A * v^2."""
    return 0.5 * 1.225 * cd * area_m2 * wind_ms ** 2


def safe_working_load(breaking_n: float, factor: float = 5.0) -> float:
    """Working load limit from a breaking load and a safety factor."""
    return breaking_n / factor


def main() -> None:
    for v in (8, 15, 25):
        load = wind_load_n(20, v)
        print(f"{v:2d} m/s wind: {load:7.0f} N, rode OK for 20 kN line: {load < safe_working_load(20000)}")


if __name__ == "__main__":
    main()
