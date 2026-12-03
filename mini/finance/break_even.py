"""Break-even analysis. Usage: python break_even.py [fixed_cost] [price] [unit_cost]"""
import math
import sys


def break_even_units(fixed: float, price: float, unit_cost: float) -> int:
    """Smallest whole number of units at which profit is >= 0."""
    margin = price - unit_cost
    if margin <= 0:
        raise ValueError("price must exceed unit cost")
    return math.ceil(fixed / margin)


def profit(units: int, fixed: float, price: float, unit_cost: float) -> float:
    return units * (price - unit_cost) - fixed


if __name__ == "__main__":
    f = float(sys.argv[1]) if len(sys.argv) > 1 else 5000
    p = float(sys.argv[2]) if len(sys.argv) > 2 else 25
    c = float(sys.argv[3]) if len(sys.argv) > 3 else 10
    be = break_even_units(f, p, c)
    print(f"Break-even: {be} units (revenue {be * p:,.2f})")
    for u in (be // 2, be, be * 2):
        print(f"{u:>7} units -> profit {profit(u, f, p, c):>10,.2f}")
