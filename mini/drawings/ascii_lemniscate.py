"""Bernoulli lemniscate (figure eight) and a nested family, in ASCII."""
import math

W, H = 71, 25
grid = [[" "] * W for _ in range(H)]
for k, ch in enumerate("*+o."):
    a = 1.0 - 0.22 * k
    for i in range(3000):
        t = 2 * math.pi * i / 3000
        d = 1 + math.sin(t) ** 2
        x = a * math.cos(t) / d * 1.4
        y = a * math.sin(t) * math.cos(t) / d * 1.4
        c = int((x / 1.5 + 1) / 2 * (W - 1) + 0.5)
        r = int((1 - (y / 1.5 * 2 + 1) / 2) * (H - 1) + 0.5)
        if 0 <= r < H and 0 <= c < W:
            grid[r][c] = ch
print("\n".join("".join(row).rstrip() for row in grid))
