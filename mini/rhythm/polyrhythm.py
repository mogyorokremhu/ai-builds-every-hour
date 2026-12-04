"""Polyrhythm grid: where do a-against-b pulses coincide?"""
from math import gcd


def grid(a: int, b: int) -> tuple[str, str, str]:
    n = a * b // gcd(a, b)
    ra = "".join("x" if i % (n // a) == 0 else "." for i in range(n))
    rb = "".join("x" if i % (n // b) == 0 else "." for i in range(n))
    both = "".join("*" if x == y == "x" else "." for x, y in zip(ra, rb))
    return ra, rb, both


def main() -> None:
    for a, b in [(3, 2), (4, 3), (5, 4), (6, 4)]:
        ra, rb, both = grid(a, b)
        print(f"{a}:{b}\n  {ra}\n  {rb}\n  {both}")
        assert both.count("*") == gcd(a, b)
    print("ok")


if __name__ == "__main__":
    main()
