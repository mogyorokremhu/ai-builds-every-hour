"""Ten's complement of a number on a fixed set of rods, with the digit-by-digit rule."""


def tens_complement(n: int, rods: int, log: list[str] | None = None) -> int:
    """Return 10**rods - n using nines-complement on each rod, then +1."""
    if not 0 <= n < 10 ** rods:
        raise ValueError("n does not fit on the rods")
    digits = str(n).zfill(rods)
    nines = [9 - int(d) for d in digits]
    if log is not None:
        log.append(f"nines: {''.join(map(str, nines))}")
    val = int("".join(map(str, nines))) + 1
    if log is not None:
        log.append(f"+1 -> {val}")
    return val


if __name__ == "__main__":
    log: list[str] = []
    r = tens_complement(358, 4, log)
    print("\n".join(log))
    assert r == 9642 and tens_complement(1, 3) == 999
    print("ok", r)
