"""Abacus multiplication by partial products: one rod pass per multiplier digit."""
from __future__ import annotations


def partial_products(a: int, b: int) -> list[tuple[int, int]]:
    """(shift, value) for each digit of b, lowest first: a*digit placed at 10**shift."""
    out = []
    for shift, ch in enumerate(reversed(str(b))):
        out.append((shift, a * int(ch) * 10 ** shift))
    return out


def multiply(a: int, b: int) -> tuple[int, list[str]]:
    """Return (product, log) accumulating partial products on one running total."""
    total, log = 0, []
    for shift, val in partial_products(a, b):
        total += val
        log.append(f"digit at 10^{shift}: add {val} -> {total}")
    return total, log


if __name__ == "__main__":
    prod, steps = multiply(47, 306)
    print("\n".join(steps))
    assert prod == 47 * 306
    print("product:", prod)
