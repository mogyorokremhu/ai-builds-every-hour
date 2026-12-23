"""Deviation of light through a prism, and the minimum-deviation refractive index."""
import math


def deviation(incidence_deg: float, apex_deg: float, n: float) -> float:
    """Total deviation in degrees for a ray hitting a prism at the given incidence angle."""
    i = math.radians(incidence_deg)
    a = math.radians(apex_deg)
    s = math.sin(i) / n
    r1 = math.asin(s)
    r2 = a - r1
    x = n * math.sin(r2)
    if abs(x) > 1:
        raise ValueError("total internal reflection inside the prism")
    return incidence_deg + math.degrees(math.asin(x)) - apex_deg


def n_from_min_deviation(apex_deg: float, dmin_deg: float) -> float:
    a, d = math.radians(apex_deg), math.radians(dmin_deg)
    return math.sin((a + d) / 2) / math.sin(a / 2)


if __name__ == "__main__":
    for color, n in [("red", 1.513), ("green", 1.519), ("violet", 1.532)]:
        vals = []
        for i in range(60, 160):
            try:
                vals.append((deviation(i / 2, 60, n), i / 2))
            except ValueError:
                pass
        best = min(vals)
        print(f"{color:7s} n={n}: min deviation {best[0]:.2f} deg at incidence {best[1]:.1f}")
    print("n from 60 deg / 38.8 deg:", round(n_from_min_deviation(60, 38.8), 3))
