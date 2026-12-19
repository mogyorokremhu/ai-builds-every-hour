"""Glen's-law ice flow: velocity profile of a glacier from surface to bed (ASCII)."""
A = 2.4e-24      # flow-rate factor, Pa^-3 s^-1 (temperate ice)
N = 3            # Glen's exponent
RHO, G = 917.0, 9.81
YEAR = 3.156e7


def surface_speed(thickness_m: float, slope_deg: float) -> float:
    """Internal-deformation surface speed in m/yr (no basal sliding)."""
    import math
    tau = RHO * G * thickness_m * math.sin(math.radians(slope_deg))
    return 2 * A * tau ** N * thickness_m / (N + 1) * YEAR


def profile(thickness_m: float, slope_deg: float, rows: int = 12):
    top = surface_speed(thickness_m, slope_deg)
    out = []
    for i in range(rows + 1):
        depth = i / rows  # 0 surface, 1 bed
        out.append((depth * thickness_m, top * (1 - depth ** (N + 1))))
    return out


if __name__ == "__main__":
    for h, s in ((100, 5), (200, 3)):
        print(f"thickness {h} m, slope {s} deg -> surface {surface_speed(h, s):.1f} m/yr")
        top = profile(h, s)[0][1]
        for d, v in profile(h, s):
            print(f"{d:6.1f} m |{'#' * int(40 * v / top):<40}| {v:6.2f}")
        print()
