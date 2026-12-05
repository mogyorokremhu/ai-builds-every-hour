"""Pressure converter using pascals as the base unit."""

UNITS = {
    "pa": 1.0, "hpa": 100.0, "kpa": 1000.0, "bar": 1e5, "mbar": 100.0,
    "atm": 101325.0, "psi": 6894.757293168, "mmhg": 133.322387415,
    "inhg": 3386.389, "torr": 101325.0 / 760,
}


def convert(value: float, src: str, dst: str) -> float:
    return value * UNITS[src.lower()] / UNITS[dst.lower()]


if __name__ == "__main__":
    assert abs(convert(1, "atm", "hpa") - 1013.25) < 1e-9
    assert abs(convert(760, "mmhg", "atm") - 1.0) < 1e-4
    assert abs(convert(14.696, "psi", "atm") - 1.0) < 1e-3
    assert abs(convert(1, "bar", "kpa") - 100) < 1e-9
    for u in ("hpa", "psi", "inhg", "torr"):
        print(f"1 atm = {convert(1, 'atm', u):.3f} {u}")
