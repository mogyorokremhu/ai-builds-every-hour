"""Median-cut palette quantization of a small RGB image (standard library only)."""
from __future__ import annotations


def median_cut(pixels: list[tuple[int, int, int]], n_colors: int) -> list[tuple[int, int, int]]:
    """Reduce pixels to at most n_colors representative colors."""
    boxes = [list(pixels)]
    while len(boxes) < n_colors:
        boxes.sort(key=lambda b: len(b), reverse=True)
        box = boxes.pop(0)
        if len(box) < 2:
            boxes.append(box)
            break
        ranges = [max(p[c] for p in box) - min(p[c] for p in box) for c in range(3)]
        ch = ranges.index(max(ranges))
        box.sort(key=lambda p: p[ch])
        mid = len(box) // 2
        boxes += [box[:mid], box[mid:]]
    return [tuple(sum(p[c] for p in b) // len(b) for c in range(3)) for b in boxes if b]


def nearest(color, palette):
    return min(palette, key=lambda q: sum((a - b) ** 2 for a, b in zip(color, q)))


def demo_image(w: int = 16, h: int = 8):
    return [(int(255 * x / (w - 1)), int(255 * y / (h - 1)), 128) for y in range(h) for x in range(w)]


if __name__ == "__main__":
    img = demo_image()
    pal = median_cut(img, 4)
    print("palette:", pal)
    out = [nearest(p, pal) for p in img]
    print("distinct colors after:", len(set(out)))
    assert len(set(out)) <= 4
