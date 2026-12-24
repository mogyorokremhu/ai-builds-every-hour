"""Convert between GTIN-8/12/13/14 by padding and re-validating check digits."""
import sys


def check_digit(body: str) -> int:
    """GS1 check digit for a body without its last digit."""
    total = sum(int(c) * (3 if i % 2 == 0 else 1) for i, c in enumerate(reversed(body)))
    return (10 - total % 10) % 10


def is_valid(gtin: str) -> bool:
    return gtin.isdigit() and len(gtin) in (8, 12, 13, 14) and check_digit(gtin[:-1]) == int(gtin[-1])


def to_gtin14(gtin: str) -> str:
    """Left-pad a valid GTIN to 14 digits (check digit is unchanged by zero padding)."""
    if not is_valid(gtin):
        raise ValueError("invalid GTIN")
    return gtin.zfill(14)


if __name__ == "__main__":
    g = sys.argv[1] if len(sys.argv) > 1 else "4006381333931"
    print(g, "valid" if is_valid(g) else "INVALID", to_gtin14(g) if is_valid(g) else "")
