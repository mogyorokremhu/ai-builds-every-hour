"""Effect of extra monthly payments on a loan. Usage: python loan_payoff_extra.py [principal] [rate_pct] [years]"""
import sys


def payoff(principal: float, annual_pct: float, years: int, extra: float = 0.0):
    """Return (months, total_interest) paying `extra` on top of the fixed payment."""
    n = years * 12
    r = annual_pct / 100 / 12
    pay = principal / n if r == 0 else principal * r / (1 - (1 + r) ** -n)
    bal, months, interest = principal, 0, 0.0
    while bal > 0.005:
        i = bal * r
        interest += i
        bal = bal + i - min(bal + i, pay + extra)
        months += 1
    return months, interest


if __name__ == "__main__":
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 200000
    rate = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
    y = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    base_m, base_i = payoff(p, rate, y)
    print(f"{'extra':>7} {'months':>7} {'interest':>12} {'saved':>11}")
    for extra in (0, 50, 100, 250, 500):
        m, i = payoff(p, rate, y, extra)
        print(f"{extra:>7} {m:>7} {i:>12,.0f} {base_i - i:>11,.0f}")
