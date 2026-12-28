"""Spoke length for a laced wheel from rim ERD, hub geometry, cross count and spoke count."""
from math import cos, pi, sqrt


def spoke_length(erd, flange_d, flange_offset, spokes, crosses, hole=2.6):
    """All lengths in mm. `flange_offset` is hub-centre to flange distance, `hole` the spoke hole diameter."""
    angle = 2 * pi * crosses / (spokes / 2)
    r_rim, r_fl = erd / 2, flange_d / 2
    return sqrt(r_rim**2 + r_fl**2 - 2 * r_rim * r_fl * cos(angle) + flange_offset**2) - hole / 2


if __name__ == "__main__":
    for x in (0, 1, 2, 3):
        print(f"{x}-cross, 32 spokes: {spoke_length(600, 58, 35, 32, x):6.1f} mm")
    assert spoke_length(600, 58, 35, 32, 3) > spoke_length(600, 58, 35, 32, 0)
