"""Posterize and ordered-dither an 8-bit channel to N levels (Bayer 4x4).

Run: python quantize_levels.py
"""
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

def posterize(v, levels):
    step = 255 / (levels - 1)
    return round(round(v / step) * step)

def dither(v, levels, x, y):
    step = 255 / (levels - 1)
    t = (BAYER[y % 4][x % 4] + 0.5) / 16 - 0.5
    return max(0, min(255, round(round(v / step + t) * step)))

if __name__ == "__main__":
    for lv in (2, 4):
        print(lv, "levels:", [posterize(v, lv) for v in (0, 64, 128, 192, 255)])
    for y in range(4):
        print("".join("#" if dither(100, 2, x, y) else "." for x in range(8)))
    avg = sum(dither(100, 2, x, y) for x in range(4) for y in range(4)) / 16
    assert abs(avg - 100) < 20
