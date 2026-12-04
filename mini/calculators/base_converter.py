"""Convert integers between bases 2-36 (with fractional part support)."""
import sys

DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def to_base(n: int, base: int) -> str:
    if not 2 <= base <= 36:
        raise ValueError("base must be 2..36")
    if n == 0:
        return "0"
    sign, n = ("-", -n) if n < 0 else ("", n)
    out = []
    while n:
        n, r = divmod(n, base)
        out.append(DIGITS[r])
    return sign + "".join(reversed(out))


def frac_to_base(x: float, base: int, places: int = 8) -> str:
    ip = int(x)
    fp = x - ip
    s = to_base(ip, base) + "."
    for _ in range(places):
        fp *= base
        d = int(fp)
        s += DIGITS[d]
        fp -= d
    return s


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 255
    for b in (2, 8, 16, 36):
        print(b, to_base(n, b), int(to_base(n, b), b) == n)
    print(frac_to_base(10.625, 2))
