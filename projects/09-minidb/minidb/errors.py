"""Friendly error rendering: show the source line with a caret at the error position."""
from __future__ import annotations


def format_error(src: str, message: str, line: int, col: int, context: int = 1) -> str:
    """Render `message` with up to `context` preceding lines and a caret under (line, col)."""
    lines = src.split("\n")
    if not 1 <= line <= len(lines):
        return f"error: {message} (line {line}, column {col})"
    first = max(1, line - context)
    width = len(str(line))
    out = [f"error: {message}", f"  --> line {line}, column {col}"]
    for no in range(first, line + 1):
        out.append(f"{str(no).rjust(width)} | {lines[no - 1].replace(chr(9), ' ')}")
    out.append(f"{' ' * width} | {' ' * (col - 1)}^")
    return "\n".join(out)
