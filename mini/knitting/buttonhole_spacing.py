"""Buttonhole spacing: even row positions for buttonholes on a band."""


def buttonhole_rows(total_rows: int, count: int, first_offset: int = 4, last_offset: int = 4) -> list[int]:
    """Row numbers (1-based) for `count` evenly spaced buttonholes."""
    if count < 1:
        raise ValueError("need at least one buttonhole")
    span = total_rows - first_offset - last_offset
    if span < 0:
        raise ValueError("band too short for the offsets")
    if count == 1:
        return [first_offset + 1 + span // 2]
    step = span / (count - 1)
    return [first_offset + 1 + round(i * step) for i in range(count)]


if __name__ == "__main__":
    print(buttonhole_rows(100, 6))
