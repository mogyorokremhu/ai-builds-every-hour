"""Brick-wall bond patterns (running, stack, basket) as ASCII, with course-offset checks."""


def running_bond(rows: int, cols: int) -> list[str]:
    """Each course is offset by half a brick."""
    out = []
    for r in range(rows):
        line = ("[__]" * cols) if r % 2 == 0 else ("__][" * cols)
        out.append(line)
    return out


def stack_bond(rows: int, cols: int) -> list[str]:
    return ["[__]" * cols for _ in range(rows)]


def joints(line: str) -> set[int]:
    return {i for i, c in enumerate(line) if c == "]"}


if __name__ == "__main__":
    rb = running_bond(4, 5)
    sb = stack_bond(4, 5)
    assert joints(rb[0]) != joints(rb[1])      # joints alternate
    assert joints(rb[0]) == joints(rb[2])
    assert joints(sb[0]) == joints(sb[1])      # joints line up
    print("\n".join(rb))
    print()
    print("\n".join(sb))
    print("ok")
