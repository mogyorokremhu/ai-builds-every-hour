"""Fixed-rate loan calculator with an amortisation table.

Usage: python loan_payment.py 10000 5.5 36
"""
import sys


def payment(principal: float, annual_pct: float, months: int) -> float:
    r = annual_pct / 1200
    return principal / months if r == 0 else principal * r / (1 - (1 + r) ** -months)


def schedule(principal: float, annual_pct: float, months: int):
    pay, bal, r = payment(principal, annual_pct, months), principal, annual_pct / 1200
    for m in range(1, months + 1):
        interest = bal * r
        bal -= pay - interest
        yield m, pay, interest, pay - interest, max(bal, 0.0)


def main(argv):
    p, rate, n = float(argv[1]), float(argv[2]), int(argv[3])
    print(f"Monthly payment: {payment(p, rate, n):.2f}")
    print(f"{'#':>3} {'interest':>9} {'principal':>10} {'balance':>10}")
    total = 0.0
    for m, pay, i, pr, b in schedule(p, rate, n):
        total += i
        if m <= 3 or m == n:
            print(f"{m:>3} {i:9.2f} {pr:10.2f} {b:10.2f}")
        elif m == 4:
            print("  ...")
    print(f"Total interest: {total:.2f}")


if __name__ == "__main__":
    main(sys.argv if len(sys.argv) == 4 else ["", "10000", "5.5", "36"])
