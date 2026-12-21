"""Compound interest: final balance for different compounding frequencies, plus the rule of 72."""
import math


def balance(principal: float, rate: float, years: float, n: int = 12) -> float:
    """Balance with n compounding periods per year (n=0 means continuous)."""
    if n == 0:
        return principal * math.exp(rate * years)
    return principal * (1 + rate / n) ** (n * years)


def years_to_double(rate: float) -> float:
    return math.log(2) / math.log(1 + rate)


if __name__ == "__main__":
    for n, label in [(1, "yearly"), (4, "quarterly"), (12, "monthly"), (365, "daily"), (0, "continuous")]:
        print(f"{label:>10}: {balance(1000, 0.05, 10, n):.2f}")
    print(f"doubling at 6%: {years_to_double(0.06):.2f} years (rule of 72: {72 / 6:.2f})")
    assert abs(balance(1000, 0.05, 1, 1) - 1050) < 1e-9
    assert abs(years_to_double(0.07) - 10.24) < 0.01
