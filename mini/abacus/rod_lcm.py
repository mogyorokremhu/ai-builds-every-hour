"""Least common multiple on the abacus: gcd by subtraction, then multiply and divide, with a log."""
from math import gcd


def lcm_with_log(a: int, b: int) -> tuple[int, list[str]]:
    log = []
    x, y = a, b
    while x != y:
        if x > y:
            x -= y
            log.append(f"subtract: left rod {x + y} -> {x}")
        else:
            y -= x
            log.append(f"subtract: right rod {y + x} -> {y}")
    g = x
    log.append(f"gcd rod = {g}")
    result = a // g * b
    log.append(f"lcm = {a} / {g} * {b} = {result}")
    assert result == a * b // gcd(a, b)
    return result, log


if __name__ == "__main__":
    for line in lcm_with_log(12, 18)[1]:
        print(line)
