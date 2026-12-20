"""ASCII shield divisions of the field: per pale, per fess, per bend, quarterly."""

W, H = 21, 9


def field(kind: str) -> str:
    rows = []
    for y in range(H):
        row = ""
        for x in range(W):
            if kind == "pale":
                ch = "A" if x < W // 2 else "B"
            elif kind == "fess":
                ch = "A" if y < H // 2 else "B"
            elif kind == "bend":
                ch = "A" if x * H > y * W else "B"
            elif kind == "quarterly":
                ch = "A" if (x < W // 2) == (y < H // 2) else "B"
            else:
                raise ValueError(f"unknown division {kind!r}")
            row += ch
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    for k in ("pale", "fess", "bend", "quarterly"):
        print(f"per {k}\n{field(k)}\n")
