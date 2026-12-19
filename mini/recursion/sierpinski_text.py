"""Recursive Sierpinski triangle drawn as text."""


def sierpinski(order: int) -> list[str]:
    """Return the rows of a Sierpinski triangle of the given order (0 = a single '*')."""
    if order == 0:
        return ["*"]
    prev = sierpinski(order - 1)
    pad = " " * (2 ** (order - 1))
    top = [pad + row + pad for row in prev]
    bottom = [row + " " + row for row in prev]
    return top + bottom


if __name__ == "__main__":
    tri = sierpinski(3)
    print("\n".join(tri))
    assert len(tri) == 8 and sum(r.count("*") for r in tri) == 3 ** 3
