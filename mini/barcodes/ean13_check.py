"""EAN-13 / UPC-A check digit calculator and validator."""
import sys


def check_digit(digits: str) -> int:
    """Check digit for the first 12 (EAN-13) or 11 (UPC-A) digits."""
    total = sum(int(d) * (3 if (len(digits) - 1 - i) % 2 == 0 else 1) for i, d in enumerate(digits))
    return (10 - total % 10) % 10


def is_valid(code: str) -> bool:
    return code.isdigit() and len(code) in (8, 12, 13) and check_digit(code[:-1]) == int(code[-1])


if __name__ == "__main__":
    for code in sys.argv[1:] or ["4006381333931", "036000291452", "96385074", "4006381333932"]:
        print(f"{code}: {'valid' if is_valid(code) else 'INVALID'} (expected check digit {check_digit(code[:-1])})")
