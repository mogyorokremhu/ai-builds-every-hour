"""Newspaper-style multi-column text layout: wrap text, then flow it across N columns."""
import sys
import textwrap

SAMPLE = ("Typography is the art and technique of arranging type to make written language "
          "legible, readable and appealing when displayed. The arrangement of type involves "
          "selecting typefaces, point sizes, line lengths, line spacing and letter spacing. ") * 2


def columns(text: str, ncols: int = 3, width: int = 22, gap: int = 3, height: int | None = None) -> str:
    lines = textwrap.wrap(text, width)
    height = height or -(-len(lines) // ncols)
    cols = [lines[i * height:(i + 1) * height] for i in range(ncols)]
    rows = []
    for r in range(height):
        rows.append((" " * gap).join((c[r] if r < len(c) else "").ljust(width) for c in cols).rstrip())
    return "\n".join(rows)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    print(columns(SAMPLE, n))
