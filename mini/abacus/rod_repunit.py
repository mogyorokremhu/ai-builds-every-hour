"""Multiply by 9, 99, 999 as a shift minus the number: n*10^k - n, with a rod log."""


def times_nines(n: int, k: int, log: list[str] | None = None) -> int:
    """n * (10**k - 1) via shift then subtract."""
    shifted = n * 10**k
    if log is not None:
        log.append(f"shift {n} left {k} rods -> {shifted}")
        log.append(f"subtract {n} -> {shifted - n}")
    return shifted - n


if __name__ == "__main__":
    for n in (0, 7, 123, 4096):
        for k in (1, 2, 3):
            assert times_nines(n, k) == n * (10**k - 1)
    log: list[str] = []
    times_nines(47, 2, log)
    print("\n".join(log))
    print("ok")
