"""Render a filet-lace chart: filled squares (1) and open mesh (0) as text."""


def render(rows: list[str]) -> str:
    """Rows of 0/1 characters to block characters."""
    widths = {len(r) for r in rows}
    if len(widths) > 1 or not rows:
        raise ValueError("rows must be non-empty and equal length")
    return "\n".join("".join("#" if c == "1" else "." for c in r) for r in rows)


def mirror(rows: list[str]) -> list[str]:
    """Mirror each row to the right for a symmetric motif."""
    return [r + r[::-1] for r in rows]


if __name__ == "__main__":
    heart = ["01100", "11110", "01111", "00111", "00011"]
    print(render(mirror(heart)))
