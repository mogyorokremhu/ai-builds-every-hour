"""Kiln firing schedule: ramp segments in degrees C per hour -> timeline."""
from dataclasses import dataclass


@dataclass
class Segment:
    rate: float  # degrees C per hour
    target: float  # degrees C
    hold: float = 0.0  # minutes


BISQUE = [Segment(100, 120, 30), Segment(150, 600), Segment(80, 750), Segment(150, 1000, 10)]


def timeline(segments, start=20.0):
    """Return (minutes, temp) waypoints for a firing schedule."""
    t, temp, pts = 0.0, start, [(0.0, start)]
    for s in segments:
        t += abs(s.target - temp) / s.rate * 60
        temp = s.target
        pts.append((t, temp))
        if s.hold:
            t += s.hold
            pts.append((t, temp))
    return pts


def render(pts, width=50):
    top = max(p[1] for p in pts)
    end = pts[-1][0] or 1
    for i in range(0, 11):
        m = end * i / 10
        temp = interp(pts, m)
        print(f"{m / 60:5.1f}h {temp:6.0f}C |{'#' * int(temp / top * width)}")


def interp(pts, m):
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if t0 <= m <= t1:
            return a if t1 == t0 else a + (b - a) * (m - t0) / (t1 - t0)
    return pts[-1][1]


if __name__ == "__main__":
    pts = timeline(BISQUE)
    render(pts)
    print(f"Total: {pts[-1][0] / 60:.1f} hours")
