"""Mass converter using kilograms as the base unit."""

UNITS = {
    "mg": 1e-6, "g": 1e-3, "kg": 1.0, "t": 1000.0,
    "oz": 0.028349523125, "lb": 0.45359237, "st": 6.35029318, "ton": 907.18474,
}


def convert(value: float, src: str, dst: str) -> float:
    return value * UNITS[src] / UNITS[dst]


def pounds_ounces(lb: float) -> str:
    whole = int(lb)
    return f"{whole} lb {(lb - whole) * 16:.1f} oz"


if __name__ == "__main__":
    print(f"1 lb = {convert(1, 'lb', 'g'):.2f} g")
    print(f"70 kg = {convert(70, 'kg', 'st'):.2f} st")
    print("3.5 kg =", pounds_ounces(convert(3.5, "kg", "lb")))
