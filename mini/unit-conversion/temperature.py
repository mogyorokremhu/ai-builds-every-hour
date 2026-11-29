"""Convert between Celsius, Fahrenheit, Kelvin and Rankine."""


def to_celsius(value: float, unit: str) -> float:
    u = unit.upper()
    if u == "C":
        return value
    if u == "F":
        return (value - 32) * 5 / 9
    if u == "K":
        return value - 273.15
    if u == "R":
        return (value - 491.67) * 5 / 9
    raise ValueError(f"unknown unit {unit}")


def from_celsius(c: float, unit: str) -> float:
    u = unit.upper()
    return {"C": c, "F": c * 9 / 5 + 32, "K": c + 273.15, "R": (c + 273.15) * 9 / 5}[u]


def convert(value: float, src: str, dst: str) -> float:
    return from_celsius(to_celsius(value, src), dst)


if __name__ == "__main__":
    for v, s in [(0, "C"), (212, "F"), (0, "K"), (100, "C")]:
        print(f"{v} {s} -> " + ", ".join(f"{convert(v, s, d):.2f} {d}" for d in "CFKR"))
