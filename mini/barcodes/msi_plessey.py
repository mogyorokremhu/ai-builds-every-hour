"""MSI Plessey check digits (Mod 10 and Mod 11)."""
import sys


def mod10(digits: str) -> int:
    """IBM-style: double every other digit from the right, Luhn-like."""
    odd = digits[-1::-2]
    even = digits[-2::-2]
    n = int("".join(odd)) * 2 if odd else 0
    total = sum(int(c) for c in str(n)) + sum(int(c) for c in even)
    return (10 - total % 10) % 10


def mod11(digits: str) -> int:
    """Weights 2..7 repeating from the right; returns 10 for 'X' cases as 0."""
    total = sum(int(c) * (2 + i % 6) for i, c in enumerate(reversed(digits)))
    r = (11 - total % 11) % 11
    return 0 if r == 10 else r


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "1234567"
    print(f"{d}: mod10={mod10(d)} mod11={mod11(d)}")
