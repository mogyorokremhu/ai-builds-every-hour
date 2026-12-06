"""Horizontal-compressed histogram drawn with braille dots (2x4 dots per cell)."""
import random
import sys

BITS = [[0x01, 0x08], [0x02, 0x10], [0x04, 0x20], [0x40, 0x80]]


def histogram(values: list[float], bins: int = 20, height: int = 4) -> str:
    """Render a histogram of values with ``bins`` bins; ``height`` text rows."""
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1.0
    counts = [0] * bins
    for v in values:
        counts[min(bins - 1, int((v - lo) / span * bins))] += 1
    peak = max(counts)
    px_h = height * 4
    cols = [round(c / peak * px_h) for c in counts]
    width = (bins + 1) // 2
    rows = []
    for r in range(height):
        line = ""
        for cx in range(width):
            code = 0
            for dx in range(2):
                b = cx * 2 + dx
                if b >= bins:
                    continue
                for dy in range(4):
                    y = (height - 1 - r) * 4 + (3 - dy)  # pixel height from bottom
                    if y < cols[b]:
                        code |= BITS[dy][dx]
            line += chr(0x2800 + code)
        rows.append(line)
    return "\n".join(rows)


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    data = [rng.gauss(0, 1) for _ in range(2000)]
    print(histogram(data, 30, 4))
