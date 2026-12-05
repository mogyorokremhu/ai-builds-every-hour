"""Soroban abacus: encode a number as bead positions and render it as ASCII."""


def digits_to_rods(n: int, rods: int = 7) -> list[tuple[int, int]]:
    """Return (heaven, earth) bead counts per rod. heaven in 0..1 (worth 5), earth in 0..4."""
    s = str(n).zfill(rods)
    if len(s) > rods:
        raise ValueError("number too large for abacus")
    return [(int(c) // 5, int(c) % 5) for c in s]


def rods_to_number(rods: list[tuple[int, int]]) -> int:
    return int("".join(str(h * 5 + e) for h, e in rods))


def render(n: int, rods: int = 7) -> str:
    cols = digits_to_rods(n, rods)
    lines = []
    # heaven row: bead up (touching bar) when active
    lines.append(" ".join("O" if h else "|" for h, _ in cols))
    lines.append(" ".join("O" if not h else "|" for h, _ in cols))
    lines.append("=" * (2 * rods - 1))
    for r in range(4):
        # earth beads: first e rows are up near bar
        lines.append(" ".join("O" if r < e else "|" for _, e in cols))
    lines.append(" ".join("|" if True else "" for _ in cols))
    return "\n".join(lines)


def add(a: int, b: int, rods: int = 7) -> int:
    return rods_to_number(digits_to_rods(a + b, rods))


if __name__ == "__main__":
    for n in (0, 7, 1234, 9876543):
        print(n)
        print(render(n))
        assert rods_to_number(digits_to_rods(n)) == n
        print()
    print("1234 + 8766 =", add(1234, 8766))
