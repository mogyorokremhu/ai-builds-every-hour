"""Energy converter using joules as the base unit."""

UNITS = {
    "j": 1.0, "kj": 1e3, "mj": 1e6, "cal": 4.184, "kcal": 4184.0,
    "wh": 3600.0, "kwh": 3.6e6, "btu": 1055.05585262, "ev": 1.602176634e-19,
    "ftlb": 1.3558179483314004,
}


def convert(value: float, src: str, dst: str) -> float:
    return value * UNITS[src.lower()] / UNITS[dst.lower()]


if __name__ == "__main__":
    assert abs(convert(1, "kwh", "mj") - 3.6) < 1e-12
    assert abs(convert(1, "kcal", "kj") - 4.184) < 1e-12
    assert abs(convert(1, "btu", "j") - 1055.05585262) < 1e-6
    assert abs(convert(1, "ev", "j") - 1.602176634e-19) < 1e-30
    for u in ("kj", "kcal", "wh", "btu"):
        print(f"1 kWh = {convert(1, 'kwh', u):.2f} {u}")
