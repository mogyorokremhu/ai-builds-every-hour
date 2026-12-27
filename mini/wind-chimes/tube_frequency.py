"""Wind chime tube frequency: free-free bar vibration of a hollow metal tube.

Usage: python tube_frequency.py [length_cm outer_mm wall_mm]
"""
import math
import sys

E = 69e9        # Young's modulus of aluminium, Pa
RHO = 2700.0    # density, kg/m^3
BETA_L = 4.730  # first free-free mode constant (beta*L)


def fundamental(length_m: float, d_out: float, wall: float) -> float:
    """First bending mode frequency (Hz) of a thin tube."""
    d_in = d_out - 2 * wall
    r_gyr = math.sqrt(d_out ** 2 + d_in ** 2) / 4  # radius of gyration
    return (BETA_L ** 2 / (2 * math.pi)) * r_gyr * math.sqrt(E / RHO) / length_m ** 2


def main() -> None:
    a = [float(x) for x in sys.argv[1:4]]
    if len(a) == 3:
        print(f"{fundamental(a[0] / 100, a[1] / 1000, a[2] / 1000):.1f} Hz")
        return
    for cm in (20, 25, 30, 35, 40, 50):
        print(f"{cm:3d} cm  ->  {fundamental(cm / 100, 0.019, 0.0012):7.1f} Hz")


if __name__ == "__main__":
    main()
