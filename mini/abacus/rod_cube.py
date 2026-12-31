"""Cube a number as square-then-multiply partial products, with a rod log."""


def cube_on_rods(n: int, log: list[str] | None = None) -> int:
    """Return n**3 by squaring then multiplying digit by digit (n >= 0)."""
    def mul(a: int, b: int) -> int:
        total = 0
        for k, d in enumerate(reversed(str(b))):
            part = a * int(d) * 10 ** k
            if log is not None:
                log.append(f"{a} x {d} shifted {k} -> {part}")
            total += part
        return total
    sq = mul(n, n)
    return mul(sq, n)


if __name__ == "__main__":
    log: list[str] = []
    r = cube_on_rods(23, log)
    print("\n".join(log))
    assert r == 23 ** 3 == 12167
    assert cube_on_rods(0) == 0 and cube_on_rods(9) == 729
    print("ok", r)
