"""Gnarl (B1/S1): every live cell with exactly one live neighbour persists; explosive growth from one cell."""
import sys


def step(live):
    counts = {}
    for (x, y) in live:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    p = (x + dx, y + dy)
                    counts[p] = counts.get(p, 0) + 1
    return {p for p, n in counts.items() if n == 1}


def render(live, r=10):
    return "\n".join("".join("#" if (x, y) in live else "." for x in range(-r, r + 1)) for y in range(-r, r + 1))


if __name__ == "__main__":
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    live = {(0, 0), (1, 0)}
    for g in range(gens):
        live = step(live)
    print(f"gen {gens}: {len(live)} cells")
    print(render(live))
