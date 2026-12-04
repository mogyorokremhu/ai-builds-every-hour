"""Gauss codes: validity check and parity (realizability) test for knot diagrams.

A Gauss code lists crossing labels in the order met travelling along the knot;
each label appears exactly twice. A planar closed curve requires every pair of
occurrences of a label to enclose an even number of other symbols between them
(Gauss's evenness condition).
"""


def is_valid(code: list[int]) -> bool:
    counts: dict[int, int] = {}
    for c in code:
        counts[c] = counts.get(c, 0) + 1
    return all(v == 2 for v in counts.values())


def satisfies_evenness(code: list[int]) -> bool:
    """Necessary condition for the code to come from a planar curve."""
    if not is_valid(code):
        return False
    first: dict[int, int] = {}
    for i, c in enumerate(code):
        if c in first:
            if (i - first[c] - 1) % 2:
                return False
        else:
            first[c] = i
    return True


def crossing_count(code: list[int]) -> int:
    return len(set(code))


if __name__ == "__main__":
    tests = {
        "trefoil 1 2 3 1 2 3": [1, 2, 3, 1, 2, 3],
        "figure-eight 1 2 3 1 4 3 2 4": [1, 2, 3, 1, 4, 3, 2, 4],
        "unknot loop 1 1": [1, 1],
        "bad 1 2 1 2": [1, 2, 1, 2],
        "bad 1 2 3": [1, 2, 3],
    }
    for name, code in tests.items():
        print(f"{name:32} valid={is_valid(code)} even={satisfies_evenness(code)} "
              f"crossings={crossing_count(code) if is_valid(code) else '-'}")
