"""Gray-world and white-patch white balance on a list of RGB pixels.

Run: python white_balance.py
"""

def gray_world(pixels):
    n = len(pixels)
    avg = [sum(p[i] for p in pixels) / n for i in range(3)]
    gray = sum(avg) / 3
    gains = [gray / a if a else 1 for a in avg]
    return [tuple(min(255, round(p[i] * gains[i])) for i in range(3)) for p in pixels], gains

def white_patch(pixels):
    mx = [max(p[i] for p in pixels) or 1 for i in range(3)]
    return [tuple(min(255, round(p[i] * 255 / mx[i])) for i in range(3)) for p in pixels]

if __name__ == "__main__":
    warm = [(200, 150, 100), (120, 90, 60), (240, 180, 120), (60, 45, 30)]
    out, gains = gray_world(warm)
    print("gains", [round(g, 3) for g in gains]); print("gray world", out)
    print("white patch", white_patch(warm))
    avg = [sum(p[i] for p in out) / len(out) for i in range(3)]
    assert max(avg) - min(avg) < 3
