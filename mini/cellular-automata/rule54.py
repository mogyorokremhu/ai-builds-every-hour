"""Rule 54: a class-4-like elementary CA with gliders, shown as a space-time diagram."""
import sys


def rule_step(row, rule=54):
    n = len(row)
    return [(rule >> (row[(i - 1) % n] * 4 + row[i] * 2 + row[(i + 1) % n])) & 1 for i in range(n)]


if __name__ == "__main__":
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    h = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    row = [0] * w
    row[w // 2] = 1
    for _ in range(h):
        print("".join("#" if c else "." for c in row))
        row = rule_step(row)
