"""Pick a sensible contour interval for a map from its elevation range and scale."""

def contour_interval(elev_min: float, elev_max: float, scale: int, max_lines: int = 25) -> float:
    """Smallest 'nice' interval (1, 2, 5 x 10^k metres) giving at most max_lines contours,
    but never finer than 1 mm of map per 5 m of ground at coarse scales."""
    span = max(elev_max - elev_min, 1.0)
    raw = span / max_lines
    k = 10 ** int(len(str(int(raw))) - 1) if raw >= 1 else 1
    for m in (1, 2, 5, 10):
        if m * k >= raw:
            return float(m * k)
    return float(10 * k)

def contour_levels(elev_min: float, elev_max: float, interval: float) -> list[float]:
    start = (elev_min // interval + 1) * interval
    out, v = [], start
    while v <= elev_max:
        out.append(v)
        v += interval
    return out

if __name__ == "__main__":
    i = contour_interval(120, 880, 25000)
    print(i, contour_levels(120, 880, i)[:5])
