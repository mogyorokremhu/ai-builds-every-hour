"""Conway's Game of Life drawn with braille cells (2x4 cells per character)."""
import sys

W, H = 40, 24


def step(cells: set, w: int = W, h: int = H) -> set:
    """Advance one generation on a wrapping w x h grid."""
    counts: dict = {}
    for x, y in cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    k = ((x + dx) % w, (y + dy) % h)
                    counts[k] = counts.get(k, 0) + 1
    return {k for k, n in counts.items() if n == 3 or (n == 2 and k in cells)}


def draw(cells: set, w: int = W, h: int = H) -> str:
    bits = {(0, 0): 0x1, (0, 1): 0x2, (0, 2): 0x4, (1, 0): 0x8, (1, 1): 0x10, (1, 2): 0x20, (0, 3): 0x40, (1, 3): 0x80}
    rows = []
    for cy in range(0, h, 4):
        row = ""
        for cx in range(0, w, 2):
            v = sum(b for (dx, dy), b in bits.items() if (cx + dx, cy + dy) in cells)
            row += chr(0x2800 + v)
        rows.append(row)
    return "\n".join(rows)


GLIDER = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}

if __name__ == "__main__":
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    cells = set(GLIDER)
    for g in range(gens):
        print(f"gen {g}\n{draw(cells)}\n")
        cells = step(cells)
