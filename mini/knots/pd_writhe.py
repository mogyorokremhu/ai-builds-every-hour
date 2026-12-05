"""Writhe and crossing count from a PD-style crossing list.

Each crossing is a tuple (a, b, c, d, sign); only the sign matters here.
"""


def writhe(crossings: list[tuple]) -> int:
    """Sum of crossing signs."""
    return sum(c[-1] for c in crossings)


def is_alternating_sign_pattern(signs: list[int]) -> bool:
    """True if signs strictly alternate."""
    return all(a != b for a, b in zip(signs, signs[1:]))


if __name__ == "__main__":
    trefoil = [(1, 5, 2, 4, -1), (3, 1, 4, 6, -1), (5, 3, 6, 2, -1)]
    print("trefoil crossings:", len(trefoil), "writhe:", writhe(trefoil))
    print("alternating signs?", is_alternating_sign_pattern([c[-1] for c in trefoil]))
