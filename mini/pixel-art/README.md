# pixel-art

Tiny bitmap experiments, standard library only.

- `sprite_to_ascii.py` — text-defined sprites rendered with block characters.
- `pbm_writer.py` — write/read plain-text PBM (P1) bitmaps with a round-trip check.
- `dither.py` — Bayer ordered and Floyd–Steinberg dithering of a gradient.
- `bresenham.py` — Bresenham lines and midpoint circles on a text canvas.
- `flood_fill.py` — paint-bucket flood fill, 4- or 8-connected.
- `scale2x.py` — Scale2x/EPX pixel-art upscaler for text sprites.
- `palette_quantize.py` — median-cut palette reduction of an RGB image.
- `outline_sprite.py` — add a 1-pixel outline around a text sprite.
- `mirror_sprite.py` — flip, rotate and symmetric-fill helpers for text sprites.
- `gradient_ramp.py` — piecewise-linear colour ramps between RGB stops, printed as hex.
- `sprite_animate.py` — two-frame text sprite animation in the terminal (`--static` prints frames).
- `sprite_sheet_pack.py` — pack several text sprites side by side into one sheet.
- `color_distance.py` — Euclidean, redmean and Lab colour distances with nearest-palette lookup.
- `sprite_diff.py` — diff two text sprites with changed-pixel count and bounding box.
- `sprite_crop.py` — auto-crop a text sprite and centre it on a fixed canvas.
