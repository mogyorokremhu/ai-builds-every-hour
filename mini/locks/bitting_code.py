"""Key bitting codes: depth strings, cut spacing and the key-space left by a depth-step rule.

Run: python bitting_code.py 35214
"""
import sys
from itertools import product


def valid_bitting(code: str, depths: int = 10, max_step: int = 7) -> bool:
    """MACS rule: adjacent cuts may differ by at most `max_step` depth units."""
    digits = [int(c) for c in code]
    if any(d >= depths for d in digits):
        return False
    return all(abs(a - b) <= max_step for a, b in zip(digits, digits[1:]))


def count_valid(pins: int, depths: int = 10, max_step: int = 7) -> int:
    """Count bitting codes of `pins` cuts that respect the MACS rule (dynamic programming)."""
    ways = [1] * depths
    for _ in range(pins - 1):
        ways = [sum(ways[j] for j in range(depths) if abs(i - j) <= max_step) for i in range(depths)]
    return sum(ways)


def neighbours(code: str, depths: int = 10) -> list[str]:
    """Codes one cut away from `code` (what a decoder tries when a single pin is misread)."""
    out = []
    for i, c in enumerate(code):
        for d in range(depths):
            if d != int(c):
                out.append(code[:i] + str(d) + code[i + 1:])
    return out


if __name__ == "__main__":
    code = sys.argv[1] if len(sys.argv) > 1 else "35214"
    print(f"{code} valid: {valid_bitting(code)}")
    print(f"valid 5-pin codes: {count_valid(5)} of {10 ** 5}")
    print(f"single-cut neighbours: {len(neighbours(code))}")
