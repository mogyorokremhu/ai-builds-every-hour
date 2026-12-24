"""Koch snowflake perimeter and area per iteration, exact with fractions; area converges to 8/5 of the triangle."""
from fractions import Fraction


def perimeter(n, side=1):
    return 3 * side * Fraction(4, 3) ** n


def area_ratio(n):
    """Area / initial triangle area after n iterations."""
    total = Fraction(1)
    added = Fraction(1, 3)
    for k in range(n):
        total += added
        added *= Fraction(4, 9)
    return total


if __name__ == "__main__":
    for n in range(6):
        print(n, perimeter(n), float(area_ratio(n)))
    assert abs(float(area_ratio(40)) - 1.6) < 1e-9
    assert area_ratio(1) == Fraction(4, 3)
    print("ok")
