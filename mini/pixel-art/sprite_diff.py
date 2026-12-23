"""Diff two text sprites: mark differing pixels and report the changed count and bounding box."""
from __future__ import annotations


def diff(a: list[str], b: list[str]) -> tuple[list[str], int, tuple[int, int, int, int] | None]:
    """Return (overlay, changed_count, bbox=(x0,y0,x1,y1)); overlay shows '.' same, 'X' changed."""
    h, w = max(len(a), len(b)), max(map(len, a + b))
    pad = lambda s: s.ljust(w)
    rows, pts = [], []
    for y in range(h):
        ra = pad(a[y]) if y < len(a) else " " * w
        rb = pad(b[y]) if y < len(b) else " " * w
        row = ""
        for x in range(w):
            if ra[x] == rb[x]:
                row += "."
            else:
                row += "X"
                pts.append((x, y))
        rows.append(row)
    bbox = None
    if pts:
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        bbox = (min(xs), min(ys), max(xs), max(ys))
    return rows, len(pts), bbox


if __name__ == "__main__":
    s1 = ["..##..", ".####.", "######", ".#..#."]
    s2 = ["..##..", ".#..#.", "######", ".#..##"]
    rows, n, bb = diff(s1, s2)
    print("\n".join(rows))
    print(f"{n} pixels differ, bbox {bb}")
    assert n == 3 and bb == (2, 1, 5, 3)
