"""Roman numeral parser/formatter with strict validation (1..3999)."""
VALS = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
        (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def to_roman(n: int) -> str:
    if not 1 <= n <= 3999:
        raise ValueError("out of range")
    out = []
    for v, s in VALS:
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)


def from_roman(s: str) -> int:
    total, i = 0, 0
    for v, sym in VALS:
        while s.startswith(sym, i):
            total += v
            i += len(sym)
    if i != len(s) or not s or to_roman(total) != s:
        raise ValueError(f"invalid roman numeral: {s!r}")
    return total


if __name__ == "__main__":
    for n in (4, 9, 14, 1994, 2026, 3999):
        r = to_roman(n)
        assert from_roman(r) == n
        print(n, r)
    for bad in ("IIII", "VX", "IC", ""):
        try:
            from_roman(bad)
        except ValueError as e:
            print("rejected:", e)
