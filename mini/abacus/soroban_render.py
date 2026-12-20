"""Render numbers on a text soroban (1 heaven bead, 4 earth beads per rod)."""


def rod(d: int) -> list[str]:
    """Return 7 text rows for a single rod showing digit d (0-9)."""
    heaven = 1 if d >= 5 else 0
    earth = d % 5
    rows = ["O" if not heaven else "|", "|" if not heaven else "O", "="]
    up = ["O"] * earth + ["|"] * (4 - earth)
    # earth beads touch the beam when active: active beads sit at top of the lower deck
    return rows + up


def render(n: int, rods: int = 6) -> str:
    digits = [int(c) for c in str(n).zfill(rods)]
    cols = [rod(d) for d in digits]
    return "\n".join(" ".join(c[r] for c in cols) for r in range(7))


def read(text: str) -> int:
    """Inverse of render: read the number back from the picture."""
    lines = text.splitlines()
    ncols = len(lines[0].split())
    value = 0
    for c in range(ncols):
        col = [ln.split()[c] for ln in lines]
        d = (5 if col[1] == "O" else 0) + col[3:].count("O")
        value = value * 10 + d
    return value


if __name__ == "__main__":
    for n in (0, 7, 1234, 98765):
        pic = render(n)
        assert read(pic) == n
        print(n); print(pic); print()
    print("ok")
