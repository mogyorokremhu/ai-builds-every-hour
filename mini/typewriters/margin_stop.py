"""Margin stop: characters per line and lines per page for a typewriter pitch (pica 10 cpi, elite 12 cpi)."""

PITCH = {"pica": 10, "elite": 12}


def chars_per_line(paper_in: float = 8.5, left_in: float = 1.0, right_in: float = 1.0, pitch: str = "pica") -> int:
    """Usable characters between the margin stops."""
    return int((paper_in - left_in - right_in) * PITCH[pitch])


def lines_per_page(paper_in: float = 11.0, top_in: float = 1.0, bottom_in: float = 1.0, spacing: int = 1) -> int:
    """Lines at 6 lines/inch single spacing, divided by the spacing setting (1, 2 or 3)."""
    return int((paper_in - top_in - bottom_in) * 6 / spacing)


if __name__ == "__main__":
    for p in PITCH:
        print(p, chars_per_line(pitch=p), "chars x", lines_per_page(), "lines single,", lines_per_page(spacing=2), "double")
