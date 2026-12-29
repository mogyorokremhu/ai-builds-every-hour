"""Casting out nines: check an addition on the rods by comparing digit-sum residues."""


def digit_root(n: int) -> int:
    """Repeated digit sum; 0 for 0, otherwise 1..9."""
    return 0 if n == 0 else 1 + (n - 1) % 9


def check_sum(addends: list[int], claimed: int) -> bool:
    """True if the claimed total passes the mod-9 check (a pass does not prove correctness)."""
    return sum(digit_root(a) for a in addends) % 9 == claimed % 9


if __name__ == "__main__":
    print(check_sum([123, 456], 579), check_sum([123, 456], 589))  # True False
