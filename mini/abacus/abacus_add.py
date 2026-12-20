"""Add numbers the way a soroban user does: digit by digit with carries, logging each bead move."""


def add_on_rods(rods: list[int], amount: int, log: list[str] | None = None) -> list[int]:
    """rods: digits, most significant first. Add `amount` (non-negative) with carry propagation."""
    rods = rods[:]
    pos = len(rods) - 1
    while amount and pos >= 0:
        d = amount % 10
        amount //= 10
        rods[pos] += d
        if log is not None:
            log.append(f"rod {pos}: +{d} -> {rods[pos]}")
        p = pos
        while p > 0 and rods[p] >= 10:
            rods[p] -= 10
            rods[p - 1] += 1
            if log is not None:
                log.append(f"rod {p}: carry to rod {p - 1}")
            p -= 1
        pos -= 1
    if rods[0] >= 10:
        raise OverflowError("abacus overflow")
    return rods


def value(rods: list[int]) -> int:
    return int("".join(map(str, rods)))


if __name__ == "__main__":
    log: list[str] = []
    r = add_on_rods([0, 0, 0, 9, 8, 7], 456, log)
    assert value(r) == 987 + 456
    print("\n".join(log)); print(value(r))
    r = [0] * 6
    total = 0
    for x in (19, 81, 250, 4999, 1):
        r = add_on_rods(r, x); total += x
        assert value(r) == total
    try:
        add_on_rods([9, 9], 1); raise SystemExit("expected overflow")
    except OverflowError:
        pass
    print("ok", total)
