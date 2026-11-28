"""Compare two mortgage offers by total cost. Usage: python mortgage_compare.py"""


def payment(principal: float, annual_pct: float, years: int) -> float:
    """Monthly payment of a fixed-rate loan."""
    r = annual_pct / 100 / 12
    n = years * 12
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def total_cost(principal: float, annual_pct: float, years: int, fees: float = 0.0) -> float:
    """Everything paid over the life of the loan including upfront fees."""
    return payment(principal, annual_pct, years) * years * 12 + fees


def balance_after(principal: float, annual_pct: float, years: int, months: int) -> float:
    """Remaining principal after `months` payments."""
    r = annual_pct / 100 / 12
    p = payment(principal, annual_pct, years)
    bal = principal
    for _ in range(months):
        bal = bal * (1 + r) - p
    return max(bal, 0.0)


def main() -> None:
    offers = {
        "A: 30y @ 6.5%, no fees": (200_000, 6.5, 30, 0),
        "B: 30y @ 6.0%, 4000 fees": (200_000, 6.0, 30, 4000),
        "C: 15y @ 5.5%, 2000 fees": (200_000, 5.5, 15, 2000),
    }
    print(f"{'offer':<28}{'monthly':>10}{'total':>14}{'owed @5y':>12}")
    for name, (pr, rate, yrs, fees) in offers.items():
        print(f"{name:<28}{payment(pr, rate, yrs):>10,.2f}{total_cost(pr, rate, yrs, fees):>14,.2f}"
              f"{balance_after(pr, rate, yrs, 60):>12,.2f}")
    best = min(offers, key=lambda k: total_cost(*offers[k]))
    print("Cheapest overall:", best)


if __name__ == "__main__":
    main()
