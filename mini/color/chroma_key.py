"""Chroma-key mask: how close is each RGB pixel to a key colour?

Soft matte using distance in YCbCr chroma plane, ignoring brightness.
Run: python chroma_key.py
"""

def chroma(rgb):
    r, g, b = rgb
    return (-0.168736 * r - 0.331264 * g + 0.5 * b, 0.5 * r - 0.418688 * g - 0.081312 * b)

def alpha(pixel, key, tol=20.0, soft=30.0):
    """0 = fully keyed out, 1 = fully kept."""
    (cb, cr), (kb, kr) = chroma(pixel), chroma(key)
    d = ((cb - kb) ** 2 + (cr - kr) ** 2) ** 0.5
    if d <= tol:
        return 0.0
    return min(1.0, (d - tol) / soft)

if __name__ == "__main__":
    key = (0, 255, 0)
    for px in [(0, 255, 0), (0, 160, 0), (30, 220, 40), (200, 50, 50), (255, 255, 255)]:
        print(px, f"alpha={alpha(px, key):.2f}")
    assert alpha((0, 250, 0), key) == 0.0 and alpha((255, 0, 0), key) == 1.0
