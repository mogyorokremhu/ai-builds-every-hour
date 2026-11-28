"""Inflation calculator: purchasing power over time. Usage: python inflation.py [amount] [inflation_pct] [years]"""
import sys


def future_price(amount: float, pct: float, years: int) -> float:
    """Price of something costing `amount` today after `years` of inflation."""
    return amount * (1 + pct / 100) ** years


def purchasing_power(amount: float, pct: float, years: int) -> float:
    """Today's-money value of `amount` received `years` from now."""
    return amount / (1 + pct / 100) ** years


def real_return(nominal_pct: float, inflation_pct: float) -> float:
    """Fisher equation: real return in percent."""
    return ((1 + nominal_pct / 100) / (1 + inflation_pct / 100) - 1) * 100


def main(argv: list[str]) -> None:
    amount = float(argv[1]) if len(argv) > 1 else 1000
    pct = float(argv[2]) if len(argv) > 2 else 3.0
    years = int(argv[3]) if len(argv) > 3 else 20
    print(f"{amount:,.2f} at {pct}% inflation")
    print(f"{'year':>4} {'future price':>14} {'buying power':>14}")
    for y in range(0, years + 1, max(1, years // 10)):
        print(f"{y:>4} {future_price(amount, pct, y):>14,.2f} {purchasing_power(amount, pct, y):>14,.2f}")
    print(f"Real return of a 7% investment: {real_return(7, pct):.2f}%")


if __name__ == "__main__":
    main(sys.argv)
