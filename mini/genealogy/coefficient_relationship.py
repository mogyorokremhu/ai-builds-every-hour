"""Wright's coefficient of relationship and kinship (inbreeding) for common relatives.

r = sum over common ancestors of (1/2)^(a+b) * (1 + F_ancestor), where a and b are the
generation counts from each person up to that ancestor.
"""


def relationship(paths: list[tuple[int, int]], ancestor_f: float = 0.0) -> float:
    """paths = [(a, b), ...], one per common-ancestor path (each shared ancestor is a pair)."""
    return sum(0.5 ** (a + b) * (1 + ancestor_f) for a, b in paths)


def inbreeding_of_child(paths: list[tuple[int, int]], ancestor_f: float = 0.0) -> float:
    """F of a child whose parents are linked by `paths` (a, b = steps from each parent to the ancestor)."""
    return sum(0.5 ** (a + b + 1) * (1 + ancestor_f) for a, b in paths)


COMMON = {
    "parent/child": [(1, 0)],
    "full siblings": [(1, 1), (1, 1)],
    "half siblings": [(1, 1)],
    "grandparent": [(2, 0)],
    "aunt/uncle": [(2, 1), (2, 1)],
    "full first cousins": [(2, 2), (2, 2)],
    "second cousins": [(3, 3), (3, 3)],
}

if __name__ == "__main__":
    for name, p in COMMON.items():
        print(f"{name:20s} r = {relationship(p):.5f}  child F = {inbreeding_of_child(p):.5f}")
