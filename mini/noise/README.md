# noise

Procedural noise in pure Python (standard library only), rendered as ASCII.

- `value_noise.py` — lattice value noise with smoothstep interpolation.
- `perlin.py` — classic gradient Perlin noise plus fractal octave layering.
- `island_map.py` — ASCII island generator: fractal noise with radial falloff (imports `perlin.py`).
- `simplex_1d.py` — 1D simplex-style gradient noise drawn as an ASCII waveform.
- `worley.py` — Worley/cellular noise: distance to the nearest random feature point.
- `histogram.py` — histogram of Perlin noise values (imports `perlin.py`).
- `domain_warp.py` — domain warping: bends one Perlin field with another (imports `perlin.py`).
- `turbulence.py` — turbulence, ridged and marble patterns from Perlin octaves (imports `perlin.py`).
- `autocorrelation.py` — autocorrelation of Perlin vs white noise (imports `perlin.py`).
- `cloud_layer.py` — ASCII cloud sky from thresholded fractal Perlin noise (imports `perlin.py`).
- `white_vs_perlin.py` — white noise and Perlin noise rendered side by side (imports `perlin.py`).
- `terrain_slice.py` — side-view terrain silhouette with a water level (imports `perlin.py`).
