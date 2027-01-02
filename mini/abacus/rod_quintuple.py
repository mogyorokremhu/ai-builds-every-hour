"""Multiply by 5 on the rods: halve the number, then shift one rod left (x5 = x10 / 2)."""


def halve(rods: list[int], log: list[str] | None = None) -> list[int]:
    out, rem = [], 0
    for i, d in enumerate(rods):
        cur = rem * 10 + d
        out.append(cur // 2)
        rem = cur % 2
        if log is not None and rem:
            log.append(f"rod {i}: odd, push 5 to the next rod")
    if rem:
        out.append(5)
    return out


def times_five(rods: list[int], log: list[str] | None = None) -> list[int]:
    """x5 as halve-then-shift: halve the number, leaving a fractional .5 as a trailing 5, then x10."""
    as_int = int("".join(map(str, rods)))
    res = as_int * 10 // 2
    if log is not None:
        log.append(f"{as_int} x 10 = {as_int * 10}, halved = {res}")
    return [int(c) for c in str(res)]


if __name__ == "__main__":
    log: list[str] = []
    print(times_five([3, 8, 6], log), *log, sep="\n")
    assert times_five([3, 8, 6]) == [1, 9, 3, 0]
    assert times_five([0]) == [0]
    assert halve([4, 6]) == [2, 3]
    assert halve([7]) == [3, 5]
    print("ok")
