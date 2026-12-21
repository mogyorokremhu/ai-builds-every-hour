"""Soroban-style subtraction with borrows, logging each rod move."""


def subtract_on_rods(rods: list[int], amount: int, log: list[str] | None = None) -> list[int]:
    """rods: digits, most significant first. Subtract non-negative `amount`; raises if result < 0."""
    if amount > int("".join(map(str, rods)) or "0"):
        raise ValueError("result would be negative")
    rods = rods[:]
    pos = len(rods) - 1
    while amount:
        d = amount % 10
        amount //= 10
        rods[pos] -= d
        if log is not None:
            log.append(f"rod {pos}: -{d}")
        p = pos
        while rods[p] < 0:
            rods[p] += 10
            rods[p - 1] -= 1
            if log is not None:
                log.append(f"rod {p}: borrow from rod {p - 1}")
            p -= 1
        pos -= 1
    return rods


if __name__ == "__main__":
    log: list[str] = []
    r = subtract_on_rods([1, 0, 0, 0], 357, log)
    assert r == [0, 6, 4, 3], r
    assert subtract_on_rods([5, 5], 55) == [0, 0]
    try:
        subtract_on_rods([0, 9], 10)
        raise SystemExit("expected error")
    except ValueError:
        pass
    print("\n".join(log))
    print("ok")
