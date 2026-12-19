"""Live-load deflection limits for bridge girders (span/800 vehicular, span/1000 with pedestrians)."""
from __future__ import annotations


def limit(span_m: float, pedestrians: bool = False) -> float:
    """Allowable live-load deflection in mm."""
    return span_m * 1000 / (1000 if pedestrians else 800)


def midspan_deflection(w_kn_m: float, span_m: float, e_gpa: float, i_m4: float) -> float:
    """5 w L^4 / (384 E I), in mm, for a simply supported girder."""
    return 5 * w_kn_m * 1e3 * span_m ** 4 / (384 * e_gpa * 1e9 * i_m4) * 1000


if __name__ == "__main__":
    for span in (20, 30, 40):
        d = midspan_deflection(12, span, 200, 0.02 * span / 20)
        print(f"{span} m: {d:6.1f} mm vs limit {limit(span):5.1f} mm -> {'OK' if d <= limit(span) else 'too flexible'}")
