"""Estimate paddling distance per stroke and trip time from cadence and speed."""
import sys

def stroke_stats(speed_kmh: float, strokes_per_min: float, distance_km: float):
    m_per_stroke = speed_kmh * 1000 / 60 / strokes_per_min
    minutes = distance_km / speed_kmh * 60
    return m_per_stroke, minutes, int(minutes * strokes_per_min)

if __name__ == "__main__":
    s, c, d = (float(x) for x in (sys.argv[1:4] or ["6", "50", "12"]))
    m, t, n = stroke_stats(s, c, d)
    print(f"{m:.2f} m/stroke, {t:.0f} min, ~{n} strokes")
