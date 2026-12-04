"""Prefix text with right-aligned line numbers and an optional gutter rule."""
import sys


def number_lines(text: str, start: int = 1, step: int = 1, sep: str = " │ ") -> str:
    """Return text with aligned line numbers."""
    lines = text.splitlines()
    if not lines:
        return ""
    w = len(str(start + step * (len(lines) - 1)))
    return "\n".join(f"{start + i * step:>{w}}{sep}{ln}" for i, ln in enumerate(lines))


if __name__ == "__main__":
    data = sys.stdin.read() if "-" in sys.argv[1:] else "alpha\nbeta\ngamma\n" * 4
    print(number_lines(data, 1, 1))
