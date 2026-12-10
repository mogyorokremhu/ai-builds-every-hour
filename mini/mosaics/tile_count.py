"""Estimate how many tesserae (and how much grout) a mosaic needs."""
import math


def tiles_needed(width_cm: float, height_cm: float, tile_cm: float, gap_cm: float = 0.2,
                 waste: float = 0.10) -> int:
    """Tiles for a rectangle, including a waste allowance for cutting."""
    pitch = tile_cm + gap_cm
    cols = math.ceil((width_cm + gap_cm) / pitch)
    rows = math.ceil((height_cm + gap_cm) / pitch)
    return math.ceil(cols * rows * (1 + waste))


def grout_litres(width_cm: float, height_cm: float, tile_cm: float, gap_cm: float = 0.2,
                 depth_cm: float = 0.5) -> float:
    """Grout volume = covered area minus tile footprint, times joint depth."""
    pitch = tile_cm + gap_cm
    area = width_cm * height_cm
    tile_area = area * (tile_cm / pitch) ** 2
    return (area - tile_area) * depth_cm / 1000


if __name__ == "__main__":
    for t in (1, 2, 5):
        n = tiles_needed(100, 60, t)
        print(f"{t} cm tesserae on 100x60 cm: {n} tiles, {grout_litres(100, 60, t):.2f} L grout")
