"""Area (base m^2) and volume (base litres) converters."""

AREA = {
    "m2": 1.0, "km2": 1e6, "cm2": 1e-4, "ha": 1e4, "acre": 4046.8564224,
    "ft2": 0.09290304, "in2": 0.00064516, "yd2": 0.83612736, "mi2": 2589988.110336,
}
VOLUME = {
    "l": 1.0, "ml": 1e-3, "m3": 1000.0, "gal": 3.785411784, "qt": 0.946352946,
    "pt": 0.473176473, "floz": 0.0295735295625, "impgal": 4.54609, "ft3": 28.316846592,
}


def convert_area(value: float, src: str, dst: str) -> float:
    return value * AREA[src] / AREA[dst]


def convert_volume(value: float, src: str, dst: str) -> float:
    return value * VOLUME[src] / VOLUME[dst]


if __name__ == "__main__":
    assert abs(convert_area(1, "ha", "m2") - 10000) < 1e-9
    assert abs(convert_area(1, "mi2", "acre") - 640) < 1e-3
    assert abs(convert_volume(1, "gal", "qt") - 4) < 1e-6
    assert abs(convert_volume(1, "m3", "l") - 1000) < 1e-9
    print(f"1 acre = {convert_area(1, 'acre', 'ft2'):.0f} ft2")
    print(f"1 US gal = {convert_volume(1, 'gal', 'l'):.4f} l")
