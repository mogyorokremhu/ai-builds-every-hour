"""How many months of expenses does your savings cover, and when will you reach a target?"""
import math


def months_covered(savings: float, monthly_expenses: float) -> float:
    return savings / monthly_expenses


def months_to_target(savings: float, monthly_saving: float, target_months: float,
                     monthly_expenses: float, annual_rate_pct: float = 0.0) -> int:
    """Months of saving needed to reach ``target_months`` of expenses (simple monthly compounding)."""
    goal = target_months * monthly_expenses
    r = annual_rate_pct / 100 / 12
    bal, m = savings, 0
    while bal < goal:
        if m > 1200:
            raise ValueError("target unreachable")
        bal = bal * (1 + r) + monthly_saving
        m += 1
    return m


if __name__ == "__main__":
    print(f"covered: {months_covered(4500, 1500):.1f} months")
    for rate in (0, 2, 4):
        print(f"6-month fund at {rate}%: {months_to_target(1000, 250, 6, 1500, rate)} months")
