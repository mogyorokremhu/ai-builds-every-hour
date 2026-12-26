"""Total grout-line length and grout volume for a rectangular tile layout."""


def grout_length(cols: int, rows: int, tile_w: float, tile_h: float) -> float:
    """Length (same unit as tiles) of all joints between tiles, not counting the outer edge."""
    return (cols - 1) * rows * tile_h + (rows - 1) * cols * tile_w


def grout_volume(cols: int, rows: int, tile_w: float, tile_h: float, joint: float, depth: float) -> float:
    """Approximate grout volume: joint width x depth x joint length."""
    return joint * depth * grout_length(cols, rows, tile_w, tile_h)


if __name__ == "__main__":
    print("joint length (cm):", grout_length(20, 15, 5, 5))
    print("grout volume (cm3):", round(grout_volume(20, 15, 5, 5, 0.3, 0.4), 1))
