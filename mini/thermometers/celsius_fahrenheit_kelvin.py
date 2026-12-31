"""Convert a temperature between Celsius, Fahrenheit, Kelvin and Rankine."""
import sys


def to_celsius(v: float, unit: str) -> float:
    u = unit.upper()
    if u == "C": return v
    if u == "F": return (v - 32) * 5 / 9
    if u == "K": return v - 273.15
    if u == "R": return (v - 491.67) * 5 / 9
    raise ValueError(f"unknown unit {unit!r}")


def from_celsius(c: float, unit: str) -> float:
    u = unit.upper()
    return {"C": c, "F": c * 9 / 5 + 32, "K": c + 273.15, "R": (c + 273.15) * 9 / 5}[u]


if __name__ == "__main__":
    v = float(sys.argv[1]) if len(sys.argv) > 1 else 37.0
    unit = sys.argv[2] if len(sys.argv) > 2 else "C"
    c = to_celsius(v, unit)
    for u in "CFKR":
        print(f"{from_celsius(c, u):10.2f} {u}")
