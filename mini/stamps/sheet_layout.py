"""Print an ASCII stamp sheet with a numbered grid and one position marked."""


def sheet(rows: int, cols: int, mark: int | None = None) -> str:
    out = []
    n = 1
    for _ in range(rows):
        line = []
        for _ in range(cols):
            cell = "XX" if n == mark else f"{n:02d}"
            line.append(f"[{cell}]")
            n += 1
        out.append(" ".join(line))
    return "\n".join(out)


def position(n: int, cols: int) -> tuple[int, int]:
    """Row and column (1-based) of stamp number n."""
    return (n - 1) // cols + 1, (n - 1) % cols + 1


if __name__ == "__main__":
    print(sheet(4, 5, mark=13))
    print("stamp 13 is at row/col", position(13, 5))
