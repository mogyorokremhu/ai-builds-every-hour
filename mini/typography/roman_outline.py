"""Generate a numbered outline (I., A., 1., a.) from indented text."""
import sys

ROMAN = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(n: int) -> str:
    """Convert 1..39 to a Roman numeral."""
    s = ""
    for v, r in ROMAN:
        while n >= v:
            s += r
            n -= v
    return s


def label(level: int, n: int) -> str:
    """Return the outline label for a given depth (0-based) and count (1-based)."""
    kind = level % 4
    if kind == 0:
        return roman(n) + "."
    if kind == 1:
        return chr(ord("A") + (n - 1) % 26) + "."
    if kind == 2:
        return str(n) + "."
    return chr(ord("a") + (n - 1) % 26) + "."


def outline(src: str, indent: int = 2) -> str:
    """Number each line according to its indentation (indent spaces per level)."""
    counts = [0]
    out = []
    for raw in src.splitlines():
        if not raw.strip():
            continue
        level = (len(raw) - len(raw.lstrip(" "))) // indent
        while len(counts) <= level:
            counts.append(0)
        del counts[level + 1:]
        counts[level] += 1
        out.append("    " * level + label(level, counts[level]) + " " + raw.strip())
    return "\n".join(out)


if __name__ == "__main__":
    demo = "Fonts\n  Serif\n    Old style\n    Modern\n  Sans\nLayout\n  Grid\n  Margins"
    print(outline(sys.stdin.read() if not sys.stdin.isatty() and len(sys.argv) > 1 else demo))
