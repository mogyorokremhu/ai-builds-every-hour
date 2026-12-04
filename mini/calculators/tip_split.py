"""Bill splitter with tip, rounding up each share to the cent."""
import math
import sys


def split(bill: float, tip_pct: float, people: int) -> tuple[float, float]:
    total = bill * (1 + tip_pct / 100)
    share = math.ceil(total / people * 100) / 100
    return round(total, 2), share


if __name__ == "__main__":
    bill = float(sys.argv[1]) if len(sys.argv) > 1 else 87.5
    total, share = split(bill, 18, 4)
    print(f"total {total:.2f}, each {share:.2f}")
