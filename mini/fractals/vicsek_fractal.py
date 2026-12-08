"""Vicsek (box) fractal: keep the centre and four arms of each 3x3 block, built by block substitution."""


def vicsek(order: int) -> list[str]:
    grid = ["#"]
    for _ in range(order):
        n = len(grid)
        blank = " " * n
        rows = []
        for br in range(3):
            for r in range(n):
                row = ""
                for bc in range(3):
                    keep = (br, bc) in {(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)}
                    row += grid[r] if keep else blank
                rows.append(row)
        grid = rows
    return grid


if __name__ == "__main__":
    g = vicsek(3)
    print("\n".join(g))
    assert sum(r.count("#") for r in g) == 5 ** 3
    print("5^3 cells filled: ok")
