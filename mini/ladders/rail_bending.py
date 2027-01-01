"""Mid-span bending deflection of a ladder rail under a point load (simply supported beam)."""


def deflection_mm(load_n: float, span_m: float, e_gpa: float, i_cm4: float) -> float:
    """delta = P L^3 / (48 E I), returned in millimetres."""
    e = e_gpa * 1e9
    i = i_cm4 * 1e-8
    return load_n * span_m ** 3 / (48 * e * i) * 1000


if __name__ == "__main__":
    for name, e, i in (("aluminium", 69, 6.0), ("fibreglass", 17, 9.0), ("wood", 11, 12.0)):
        print(f"{name:10s} rail: {deflection_mm(500, 3.0, e, i):.1f} mm at 500 N, 3 m span")
