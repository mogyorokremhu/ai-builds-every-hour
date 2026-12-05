"""Slide rule: multiply and divide by adding logarithms on a C/D scale, with 3-digit accuracy."""
import math


def position(x: float) -> float:
    """Position on the D scale (0..1) of a number in [1, 10)."""
    return math.log10(x)


def normalize(x: float) -> tuple[float, int]:
    e = math.floor(math.log10(x))
    return x / 10 ** e, e


def multiply(a: float, b: float, resolution: int = 3) -> float:
    """Multiply by adding scale positions; reading is rounded to `resolution` sig digits."""
    ma, ea = normalize(a)
    mb, eb = normalize(b)
    pos = position(ma) + position(mb)
    e = ea + eb
    if pos >= 1:
        pos -= 1
        e += 1
    m = 10 ** pos
    m = round(m, resolution - 1)  # reading error of the cursor
    return m * 10 ** e


def divide(a: float, b: float, resolution: int = 3) -> float:
    ma, ea = normalize(a)
    mb, eb = normalize(b)
    pos = position(ma) - position(mb)
    e = ea - eb
    if pos < 0:
        pos += 1
        e -= 1
    return round(10 ** pos, resolution - 1) * 10 ** e


if __name__ == "__main__":
    print("2 x 3 =", multiply(2, 3))
    print("45 x 12 =", multiply(45, 12), "(exact 540)")
    print("7 / 8 =", divide(7, 8))
    assert abs(multiply(45, 12) - 540) < 2
    assert abs(divide(7, 8) - 0.875) < 0.01
