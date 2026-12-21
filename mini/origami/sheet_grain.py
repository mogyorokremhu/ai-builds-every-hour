"""Paper grain: which way a sheet bends easily, and how many cuts waste the least stock."""
from __future__ import annotations


def easy_fold_direction(sheet_w: float, sheet_h: float, grain: str) -> str:
    """Folding parallel to the grain is clean. grain is 'long' or 'short' (along that sheet side)."""
    if grain not in ("long", "short"):
        raise ValueError("grain must be 'long' or 'short'")
    long_side = "width" if sheet_w >= sheet_h else "height"
    short_side = "height" if long_side == "width" else "width"
    return f"fold parallel to the {long_side if grain == 'long' else short_side}"


def squares_from_sheet(w: float, h: float, side: float) -> tuple[int, float]:
    """Origami squares that fit in a w x h sheet and the fraction of stock wasted."""
    n = int(w // side) * int(h // side)
    return n, 1 - n * side * side / (w * h)


if __name__ == "__main__":
    print(easy_fold_direction(297, 210, "long"))
    n, waste = squares_from_sheet(297, 210, 105)
    print(f"A4 gives {n} squares of 105 mm, {waste:.1%} wasted")
