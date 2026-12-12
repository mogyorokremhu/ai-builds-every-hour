"""Check that paper grain runs parallel to the spine for a given sheet and fold."""
import sys


def grain_ok(sheet_w: float, sheet_h: float, grain_along: str, folds: int) -> bool:
    """Grain direction ('w' or 'h') after each fold: the folded sheet swaps its long side."""
    w, h, g = sheet_w, sheet_h, grain_along
    for _ in range(folds):
        if w >= h:
            w /= 2
        else:
            h /= 2
        # after folding the page's spine is its long (vertical) edge; grain must follow it
    spine_axis = "h" if h >= w else "w"
    return g == spine_axis


if __name__ == "__main__":
    g = sys.argv[1] if len(sys.argv) > 1 else "h"
    print("grain parallel to spine:", grain_ok(700, 500, g, 3))
