"""Turn a small pixel chart into a tapestry weaving plan (row-by-row color runs)."""

CHART = [
    "..RRRR..",
    ".RRRRRR.",
    "RRWRRWRR",
    "RRRRRRRR",
    ".RRWWRR.",
    "..RRRR..",
]
COLORS = {".": "background", "R": "red", "W": "white"}


def runs(row: str) -> list[tuple[str, int]]:
    out: list[tuple[str, int]] = []
    for ch in row:
        if out and out[-1][0] == ch:
            out[-1] = (ch, out[-1][1] + 1)
        else:
            out.append((ch, 1))
    return out


def plan(chart: list[str]) -> list[str]:
    lines = []
    for i, row in enumerate(reversed(chart), 1):  # weave from the bottom up
        parts = ", ".join(f"{COLORS[c]} x{n}" for c, n in runs(row))
        lines.append(f"pick {i}: {parts}")
    return lines


if __name__ == "__main__":
    print("\n".join(plan(CHART)))
