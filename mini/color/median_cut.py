"""Reduce a list of RGB pixels to a palette with median-cut quantisation.

Usage: python median_cut.py [n_colors]   (demo uses a synthetic gradient image)
"""
import sys
from typing import Sequence

Pixel = tuple[int, int, int]


def median_cut(pixels: Sequence[Pixel], n: int) -> list[Pixel]:
    """Return up to ``n`` representative colours (average of each final box)."""
    boxes = [list(pixels)]
    while len(boxes) < n:
        boxes.sort(key=len, reverse=True)
        box = boxes.pop(0)
        if len(box) < 2:
            boxes.append(box)
            break
        ranges = [max(p[i] for p in box) - min(p[i] for p in box) for i in range(3)]
        ch = ranges.index(max(ranges))
        box.sort(key=lambda p: p[ch])
        mid = len(box) // 2
        boxes += [box[:mid], box[mid:]]
    return [tuple(round(sum(p[i] for p in b) / len(b)) for i in range(3)) for b in boxes if b]  # type: ignore


def nearest(palette: Sequence[Pixel], p: Pixel) -> int:
    return min(range(len(palette)), key=lambda i: sum((a - b) ** 2 for a, b in zip(palette[i], p)))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    img = [(x * 8 % 256, y * 8 % 256, (x + y) * 4 % 256) for y in range(32) for x in range(32)]
    pal = median_cut(img, n)
    for c in pal:
        print("#%02x%02x%02x" % c, sum(nearest(pal, p) == pal.index(c) for p in img), "pixels")
