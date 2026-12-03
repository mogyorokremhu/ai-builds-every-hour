"""Round-trip currency conversion loss with spreads. Usage: python currency_roundtrip.py [amount] [spread_pct]"""
import sys


def roundtrip(amount: float, spread_pct: float, trips: int = 1) -> float:
    """Convert A->B->A `trips` times; each leg loses spread_pct percent."""
    leg = 1 - spread_pct / 100
    return amount * leg ** (2 * trips)


if __name__ == "__main__":
    amt = float(sys.argv[1]) if len(sys.argv) > 1 else 1000
    sp = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
    for t in (1, 2, 5, 10):
        end = roundtrip(amt, sp, t)
        print(f"{t:>2} round trips: {end:>9,.2f}  (lost {amt - end:,.2f}, {100 * (1 - end / amt):.1f}%)")
