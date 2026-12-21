# tilings

Tilings and subdivisions, each self-contained with a built-in check.

- `penrose_ratio.py` — Robinson triangle deflation; thick/thin ratio converges to φ.
- `truchet.py` — ASCII Truchet tiles forming maze-like patterns.
- `hex_grid.py` — axial hex coordinates: distance, neighbours, ring sizes.
- `square_tilings.py` — domino tilings of m x n boards via bitmask DP (8x8 = 12,988,816).
- `triangle_grid.py` — triangle counts in a triangular grid plus an ASCII drawing.
- `schwarz_grid.py` — which regular polygons tile, and vertex configurations summing to 360°.
- `fibonacci_word.py` — 1-D aperiodic tiling by L/S tiles; ratio tends to φ.
- `brick_bond.py` — running and stack bond brick patterns with joint checks.
- `cairo_count.py` — Cairo pentagonal tiling counts and angle-sum check.
- `ammann_beenker.py` — Ammann-Beenker inflation matrix; rhomb/square ratio tends to 1/√2, silver ratio.
- `spiral_tiling.py` — Fibonacci squares spiral into a gap-free rectangle (89 x 55 for 10 squares).
- `wallpaper_groups.py` — the 17 wallpaper groups by lattice; orbifold cost check (all equal 2).
- `tromino_tiling.py` — L-tromino tiling of a 2^n board with one hole by divide and conquer.
- `lozenge_count.py` — MacMahon's formula for hexagon lozenge tilings, checked against plane-partition brute force.
- `wang_tiles.py` — backtracking fill of a grid with Wang tiles, edge-match verifier and ASCII render.
