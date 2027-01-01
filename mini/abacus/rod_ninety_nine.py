"""Complements against 100: how far each number on two rods is from a full hundred."""


def hundred_complement(n: int) -> int:
    """Return 100 - n for 0 <= n <= 100."""
    if not 0 <= n <= 100:
        raise ValueError("n must be 0..100")
    return 100 - n


def rod_steps(n: int) -> list[str]:
    """Digit view: nines-complement each rod, add one to the lowest."""
    t, u = divmod(n, 10)
    return [f"tens {t} -> {9 - t}", f"units {u} -> {9 - u}, +1 = {10 - u}", f"result {hundred_complement(n)}"]


if __name__ == "__main__":
    for n in (0, 7, 36, 99, 100):
        assert n + hundred_complement(n) == 100
    assert hundred_complement(36) == 64
    for line in rod_steps(36):
        print(line)
    print("ok")
