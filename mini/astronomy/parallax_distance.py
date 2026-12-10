"""Distance from stellar parallax: d[pc] = 1 / p[arcsec]."""
LY_PER_PC = 3.26156


def distance_pc(parallax_mas: float) -> float:
    if parallax_mas <= 0:
        raise ValueError("parallax must be positive")
    return 1000.0 / parallax_mas


if __name__ == "__main__":
    for name, p in [("Proxima Centauri", 768.07), ("Sirius", 379.21), ("Vega", 130.23)]:
        d = distance_pc(p)
        print(f"{name:17s} {d:7.3f} pc = {d * LY_PER_PC:6.2f} ly")
