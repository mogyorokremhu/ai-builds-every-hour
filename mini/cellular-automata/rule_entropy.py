"""Row entropy of elementary CA rules: how random does each rule's space-time diagram look?"""
import math
from collections import Counter


def evolve(rule, width=101, steps=100):
    row = [0] * width
    row[width // 2] = 1
    rows = [row]
    for _ in range(steps):
        row = [(rule >> (row[(i - 1) % width] * 4 + row[i] * 2 + row[(i + 1) % width])) & 1 for i in range(width)]
        rows.append(row)
    return rows


def block_entropy(rows, k=3):
    c = Counter(tuple(r[i:i + k]) for r in rows for i in range(len(r) - k))
    total = sum(c.values())
    return -sum(v / total * math.log2(v / total) for v in c.values())


if __name__ == "__main__":
    for rule in (0, 30, 90, 110, 150, 184, 54, 250):
        print(f"rule {rule:3}: 3-block entropy {block_entropy(evolve(rule)):.3f} bits (max 3.000)")
