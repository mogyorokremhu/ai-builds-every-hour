"""Auto-crop a text sprite to its non-background content and pad it back to a fixed size."""
from __future__ import annotations


def crop(rows: list[str], bg: str = ".") -> list[str]:
    """Trim fully-background rows and columns from every side."""
    cells = [(x, y) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch != bg]
    if not cells:
        return []
    x0, x1 = min(c[0] for c in cells), max(c[0] for c in cells)
    y0, y1 = min(c[1] for c in cells), max(c[1] for c in cells)
    return [r[x0:x1 + 1].ljust(x1 - x0 + 1, bg) for r in rows[y0:y1 + 1]]


def pad_to(rows: list[str], w: int, h: int, bg: str = ".") -> list[str]:
    """Centre the sprite on a w x h canvas."""
    if not rows:
        return [bg * w for _ in range(h)]
    sh, sw = len(rows), len(rows[0])
    if sw > w or sh > h:
        raise ValueError("sprite larger than canvas")
    left, top = (w - sw) // 2, (h - sh) // 2
    out = [bg * w for _ in range(h)]
    for i, r in enumerate(rows):
        out[top + i] = bg * left + r + bg * (w - left - sw)
    return out


if __name__ == "__main__":
    s = ["........", "..##....", "..####..", "..##....", "........"]
    c = crop(s)
    print("\n".join(c)); print()
    print("\n".join(pad_to(c, 7, 5)))
    assert c == ["##..", "####", "##.."]
