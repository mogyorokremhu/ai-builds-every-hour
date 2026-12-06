"""Draw a hexagonal honeycomb patch in ASCII; cells counted by ring (1, 6, 12, 18...)."""


def cells_in_rings(rings: int) -> int:
    """Total hex cells in a patch with `rings` rings around the centre: 3r(r+1)+1."""
    return 3 * rings * (rings + 1) + 1


def draw(rings: int = 3) -> str:
    lines = []
    for r in range(-rings, rings + 1):
        count = 2 * rings + 1 - abs(r)
        indent = " " * (abs(r) * 2)
        lines.append(indent + "".join("(_) " for _ in range(count)))
    return "\n".join(lines)


def main() -> None:
    for n in range(4):
        print(n, "rings ->", cells_in_rings(n), "cells")
    print(draw(3))


if __name__ == "__main__":
    main()
