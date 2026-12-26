"""Doubling and halving on the rods: double by adding the number to itself, halve right to left."""
from __future__ import annotations


def double_rods(number: int) -> tuple[int, list[str]]:
    """Double digit by digit from the right with carries; returns (result, log)."""
    log: list[str] = []
    carry = 0
    out: list[int] = []
    for pos, c in enumerate(reversed(str(number))):
        v = int(c) * 2 + carry
        out.append(v % 10)
        log.append(f"rod {pos}: {c}x2+{carry}={v} -> write {v % 10}, carry {v // 10}")
        carry = v // 10
    if carry:
        out.append(carry)
        log.append(f"new rod {len(out) - 1}: carry {carry}")
    return int("".join(map(str, reversed(out)))), log


def halve_rods(number: int) -> tuple[int, int, list[str]]:
    """Halve from the left; the remainder moves to the next rod as +10. Returns (quotient, rem, log)."""
    log: list[str] = []
    rem = 0
    out: list[int] = []
    for pos, c in enumerate(str(number)):
        v = rem * 10 + int(c)
        out.append(v // 2)
        log.append(f"rod {pos}: {v}/2 = {v // 2} r{v % 2}")
        rem = v % 2
    return int("".join(map(str, out))), rem, log


if __name__ == "__main__":
    for n in (0, 7, 45, 999, 12345):
        d, _ = double_rods(n)
        assert d == n * 2
        q, r, _ = halve_rods(n)
        assert (q, r) == divmod(n, 2)
        assert halve_rods(d)[:2] == (n, 0)
    d, log = double_rods(478)
    print(d); print("\n".join(log))
    q, r, log = halve_rods(957)
    print(q, r); print("\n".join(log))
    print("ok")
