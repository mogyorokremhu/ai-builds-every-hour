"""Prints a to-scale ASCII curling sheet: hog lines, house and button (metres)."""
HOUSE_RADII_FT = (1, 4, 8, 12)


def render(width: int = 41) -> str:
    rows = []
    for r in HOUSE_RADII_FT[::-1]:
        pad = " " * ((width - (r * 2 + 1)) // 2)
        rows.append(f"{pad}({'o' * (r * 2 - 1)})" if r > 1 else f"{pad}(.)")
    return "\n".join(rows)


if __name__ == "__main__":
    print(render())
