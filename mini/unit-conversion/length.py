"""Length converter using metres as the base unit."""

UNITS = {
    "mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
    "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344,
    "nmi": 1852.0, "ly": 9.4607304725808e15,
}


def convert(value: float, src: str, dst: str) -> float:
    return value * UNITS[src] / UNITS[dst]


def pretty_feet(feet: float) -> str:
    whole = int(feet)
    inches = (feet - whole) * 12
    return f"{whole}' {inches:.1f}\""


if __name__ == "__main__":
    print(f"1 mi = {convert(1, 'mi', 'km'):.4f} km")
    print(f"100 m = {convert(100, 'm', 'yd'):.2f} yd")
    print(f"1 ly = {convert(1, 'ly', 'km'):.4e} km")
    print("1.83 m =", pretty_feet(convert(1.83, "m", "ft")))
