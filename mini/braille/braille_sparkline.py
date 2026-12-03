"""Compact two-column braille sparklines for a list of numbers."""
import sys

LEFT = [0x40, 0x04, 0x02, 0x01]
RIGHT = [0x80, 0x20, 0x10, 0x08]


def sparkline(values: list) -> str:
    """Each character shows two values as bars of height 0-4 (left, right)."""
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    hs = [round((v - lo) / span * 4) for v in values]
    if len(hs) % 2:
        hs.append(0)
    out = ""
    for i in range(0, len(hs), 2):
        v = sum(LEFT[:hs[i]][j] for j in range(hs[i])) | sum(RIGHT[j] for j in range(hs[i + 1]))
        out += chr(0x2800 + v)
    return out


if __name__ == "__main__":
    data = [float(a) for a in sys.argv[1:]] or [1, 3, 2, 5, 8, 13, 8, 5, 3, 2, 1, 0]
    print(sparkline(data))
