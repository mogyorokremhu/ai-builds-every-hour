"""Linking number of a two-component link from signed crossings.

Each crossing is (component_a, component_b, sign) with sign +1 or -1.
The linking number is half the sum of signs of crossings *between* the
two components (self-crossings are ignored).
"""


def linking_number(crossings: list[tuple[int, int, int]]) -> float:
    """Return half the signed count of inter-component crossings."""
    total = sum(s for a, b, s in crossings if a != b)
    return total / 2


if __name__ == "__main__":
    hopf = [(1, 2, 1), (2, 1, 1)]
    whitehead = [(1, 2, 1), (2, 1, -1), (1, 2, 1), (2, 1, -1), (1, 1, 1)]
    print("Hopf link:", linking_number(hopf))
    print("Whitehead link:", linking_number(whitehead))
