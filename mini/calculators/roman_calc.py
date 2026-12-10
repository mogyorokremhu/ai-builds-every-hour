"""Calculator that works in Roman numerals: python roman_calc.py "XIV + XXIX * II"."""
import re
import sys

VALS = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
        (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def to_roman(n: int) -> str:
    if not 0 < n < 4000:
        raise ValueError(f"{n} cannot be written in Roman numerals")
    out = ""
    for v, s in VALS:
        while n >= v:
            out += s
            n -= v
    return out


def from_roman(s: str) -> int:
    n, i = 0, 0
    for v, sym in VALS:
        while s.startswith(sym, i):
            n += v
            i += len(sym)
    if i != len(s) or to_roman(n) != s:
        raise ValueError(f"bad Roman numeral {s!r}")
    return n


def evaluate(expr: str) -> int:
    toks = re.findall(r"[IVXLCDM]+|[-+*/()]", expr.upper())
    py = "".join(str(from_roman(t)) if t[0] in "IVXLCDM" else t for t in toks).replace("/", "//")
    return eval(py, {"__builtins__": {}})  # digits and operators only


if __name__ == "__main__":
    e = " ".join(sys.argv[1:]) or "XIV + XXIX * II"
    v = evaluate(e)
    print(f"{e} = {to_roman(v)} ({v})")
