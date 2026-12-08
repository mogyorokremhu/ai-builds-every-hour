"""Show the time with Roman numerals, as on a clock face."""


def roman(n: int) -> str:
    out = ""
    for v, s in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out or "N"  # nulla = zero


def roman_time(h: int, m: int) -> str:
    return f"{roman(h)}:{roman(m)}"


if __name__ == "__main__":
    for h, m in ((0, 0), (4, 9), (12, 45), (23, 59)):
        print(f"{h:02d}:{m:02d} -> {roman_time(h, m)}")
