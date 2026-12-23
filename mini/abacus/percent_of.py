"""Percentages on the abacus: compute p% of n by moving the decimal rods, with integer arithmetic only."""
from fractions import Fraction


def percent_of(p: Fraction | int, n: int) -> Fraction:
    """p% of n, exactly."""
    return Fraction(p) * n / 100


def percent_steps(p: int, n: int) -> list[str]:
    """Rod steps: take 1% (shift two rods), then multiply by p."""
    one = Fraction(n, 100)
    return [f"1% of {n} = {one} (shift two rods right)",
            f"{p} x {one} = {p * one}"]


if __name__ == "__main__":
    assert percent_of(15, 240) == 36
    assert percent_of(Fraction(5, 2), 80) == 2
    assert percent_steps(15, 240)[-1].endswith("= 36")
    print("\n".join(percent_steps(15, 240)))
    print("ok")
