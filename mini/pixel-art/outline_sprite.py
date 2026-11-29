"""Add a 1-pixel outline around a text sprite ('.' = empty, '#' = filled, 'o' = outline)."""


def outline(rows: list[str], fill: str = "#", edge: str = "o", empty: str = ".") -> list[str]:
    h, w = len(rows), len(rows[0])
    out = [[empty] * (w + 2) for _ in range(h + 2)]
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == fill:
                out[y + 1][x + 1] = fill
    for y in range(h):
        for x in range(w):
            if rows[y][x] != fill:
                continue
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + 1 + dy, x + 1 + dx
                if out[yy][xx] == empty:
                    out[yy][xx] = edge
    return ["".join(r) for r in out]


if __name__ == "__main__":
    spr = ["..##..", ".####.", "######", ".####.", "..##.."]
    res = outline(spr)
    print("\n".join(res))
    assert len(res) == 7 and len(res[0]) == 8 and res[0].count("o") == 2
