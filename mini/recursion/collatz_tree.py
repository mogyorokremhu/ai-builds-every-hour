"""Recursive Collatz helpers: sequence, stopping time and inverse-tree levels."""


def collatz(n: int) -> list[int]:
    """Return the Collatz sequence from n down to 1, recursively."""
    if n == 1:
        return [1]
    return [n] + collatz(n // 2 if n % 2 == 0 else 3 * n + 1)


def predecessors(n: int) -> list[int]:
    """Numbers that reach n in one Collatz step."""
    out = [2 * n]
    if n > 4 and (n - 1) % 3 == 0 and ((n - 1) // 3) % 2 == 1:
        out.append((n - 1) // 3)
    return out


def tree_levels(depth: int, root: int = 1) -> list[list[int]]:
    """Levels of the inverse Collatz tree, recursively."""
    if depth == 0:
        return [[root]]
    levels = tree_levels(depth - 1, root)
    nxt = [p for n in levels[-1] for p in predecessors(n)]
    return levels + [nxt]


if __name__ == "__main__":
    print(collatz(27)[:10], "... length", len(collatz(27)))
    for i, lvl in enumerate(tree_levels(7)):
        print(i, lvl)
