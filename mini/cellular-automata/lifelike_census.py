"""Census of Life-like rules: run each B/S rule from one random soup and report density."""
import random

RULES = {"Life": ("3", "23"), "HighLife": ("36", "23"), "Seeds": ("2", ""), "Day&Night": ("3678", "34678"),
         "Anneal": ("4678", "35678"), "Replicator": ("1357", "1357")}


def step(grid, birth, survive):
    h, w = len(grid), len(grid[0])
    out = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            n = sum(grid[(y + dy) % h][(x + dx) % w] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy)
            out[y][x] = int(str(n) in (survive if grid[y][x] else birth))
    return out


if __name__ == "__main__":
    for name, (b, s) in RULES.items():
        random.seed(3)
        g = [[int(random.random() < 0.3) for _ in range(32)] for _ in range(32)]
        dens = []
        for i in range(60):
            g = step(g, b, s)
            if i % 20 == 19:
                dens.append(sum(map(sum, g)) / 1024)
        print(f"{name:11} B{b}/S{s}  density@20/40/60: " + " ".join(f"{d:.2f}" for d in dens))
