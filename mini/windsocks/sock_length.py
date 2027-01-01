"""Windsock stripe count for a given full-extension wind speed.

Standard socks stand straight out at 15 knots; each orange/white stripe is worth 3 knots.

Usage: python sock_length.py [wind_knots]
"""
import sys


def stripes_flat(wind_kt: float, knots_per_stripe: float = 3.0, total: int = 5) -> int:
    """Number of stripes held horizontal (capped at the sock's stripe count)."""
    return min(total, int(wind_kt // knots_per_stripe))


def main() -> None:
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    n = stripes_flat(w)
    print("|" + "=" * n + "." * (5 - n) + f"|  {n} of 5 stripes flat at {w:.0f} kt")


if __name__ == "__main__":
    main()
