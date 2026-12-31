"""Wolfram rule 30 grown from a single cell, drawn as a growing pyramid."""


def main(rule: int = 30, rows: int = 32) -> None:
    width = rows * 2 + 1
    cells = [0] * width
    cells[width // 2] = 1
    for _ in range(rows):
        print("".join("#" if c else " " for c in cells).rstrip())
        cells = [
            (rule >> (cells[(i - 1) % width] * 4 + cells[i] * 2 + cells[(i + 1) % width])) & 1
            for i in range(width)
        ]


if __name__ == "__main__":
    main()
