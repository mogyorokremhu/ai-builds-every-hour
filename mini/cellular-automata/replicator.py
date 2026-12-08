"""Replicator (B1357/S1357): every pattern copies itself into four copies, XOR-style."""
import sys


def step(cells):
    n = {}
    for (x, y) in cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    n[(x + dx, y + dy)] = n.get((x + dx, y + dy), 0) + 1
    odd = {c for c, k in n.items() if k % 2 == 1}
    return odd


def show(cells, r=12):
    return "\n".join("".join("#" if (x, y) in cells else "." for x in range(-r, r + 1)) for y in range(-r, r + 1))


if __name__ == "__main__":
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    cells = {(0, 0), (1, 0), (0, 1)}
    for _ in range(gens):
        cells = step(cells)
    print(show(cells))
    print("cells:", len(cells))
