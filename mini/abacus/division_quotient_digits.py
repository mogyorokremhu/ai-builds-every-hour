"""Short division on rods: find each quotient digit by repeated subtraction."""
from __future__ import annotations


def divide(dividend: int, divisor: int) -> tuple[int, int, list[str]]:
    """Return (quotient, remainder, log), one quotient digit per step."""
    if divisor <= 0:
        raise ValueError("divisor must be positive")
    rem, q, log = 0, 0, []
    for ch in str(dividend):
        rem = rem * 10 + int(ch)
        digit = 0
        while rem >= divisor:
            rem -= divisor
            digit += 1
        q = q * 10 + digit
        log.append(f"bring down {ch}: digit {digit}, remainder {rem}")
    return q, rem, log


if __name__ == "__main__":
    q, r, steps = divide(7854, 12)
    print("\n".join(steps))
    assert (q, r) == divmod(7854, 12)
    print(f"7854 / 12 = {q} rem {r}")
