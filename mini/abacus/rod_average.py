"""Average a list of numbers on the abacus: add everything, then divide with a remainder rod."""


def average_on_rods(values: list[int]) -> tuple[int, int, int]:
    """Return (whole part, remainder, count) so average = whole + remainder/count."""
    if not values:
        raise ValueError("need at least one number")
    total = 0
    for v in values:
        total += v
    n = len(values)
    return total // n, total % n, n


if __name__ == "__main__":
    whole, rem, n = average_on_rods([12, 15, 20, 9])
    print(f"average = {whole} and {rem}/{n}")
    assert (whole, rem, n) == (14, 0, 4)
    assert average_on_rods([1, 2]) == (1, 1, 2)
    assert average_on_rods([5]) == (5, 0, 1)
    print("ok")
