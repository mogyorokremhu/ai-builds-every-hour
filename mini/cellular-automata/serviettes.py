"""Serviettes (B234/S): cells never survive; a single seed blooms into lace-like patterns."""
import sys

BIRTH = {2, 3, 4}


def step(cells):
    n = {}
    for (x, y) in cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    n[(x + dx, y + dy)] = n.get((x + dx, y + dy), 0) + 1
    return {c for c, k in n.items() if k in BIRTH}


if __name__ == "__main__":
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    cells = {(0, 0), (1, 0)}
    for g in range(gens):
        cells = step(cells)
    r = gens + 2
    for y in range(-r, r + 1):
        print("".join("#" if (x, y) in cells else "." for x in range(-r, r + 1)))
    print("population:", len(cells))
