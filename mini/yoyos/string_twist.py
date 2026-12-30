"""Twist build-up in a yo-yo string: each throw adds turns; how many before it kinks or tangles.

Usage: python string_twist.py [turns_per_throw] [kink_turns_per_m] [string_m]
"""
import sys


def twist_after(throws: int, per_throw: float) -> float:
    """Net turns accumulated after a number of same-handed throws."""
    return throws * per_throw


def throws_until_kink(per_throw: float, kink_per_m: float, length: float) -> int:
    """Throws before turns per metre exceed the kink limit."""
    limit = kink_per_m * length
    n = 0
    while twist_after(n + 1, per_throw) <= limit:
        n += 1
    return n


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    per, kink, length = (a + [1.0, 4.0, 0.9][len(a):])[:3]
    print(f"safe throws: {throws_until_kink(per, kink, length)}")
    for n in (5, 10, 20):
        print(f"{n} throws -> {twist_after(n, per):.1f} turns ({twist_after(n, per) / length:.1f}/m)")


if __name__ == "__main__":
    main()
