"""Stock split and reverse split calculator. Run: python stock_split.py [shares] [price] [ratio_new:old]."""
import sys


def split(shares: float, price: float, new: int, old: int) -> tuple[float, float]:
    """Return (new_shares, new_price) for a new:old split; total value is unchanged."""
    factor = new / old
    return shares * factor, price / factor


if __name__ == "__main__":
    shares = float(sys.argv[1]) if len(sys.argv) > 1 else 100
    price = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
    for new, old in ((2, 1), (3, 1), (3, 2), (1, 10)):
        s, p = split(shares, price, new, old)
        print(f"{new}:{old}  {s:g} shares @ {p:.2f}  value {s * p:.2f}")
