"""Gross lift of a helium balloon from volume and temperature.

Usage: python helium_lift.py [volume_m3] [temp_c]
Lift = V * (rho_air - rho_helium); densities scale with 1/T at 1 atm.
"""
import sys

R_AIR, R_HE = 287.05, 2077.1  # J/(kg K)
P = 101325.0


def density(r_specific: float, temp_c: float) -> float:
    return P / (r_specific * (temp_c + 273.15))


def gross_lift_kg(volume: float, temp_c: float = 15.0) -> float:
    return volume * (density(R_AIR, temp_c) - density(R_HE, temp_c))


def main() -> None:
    v = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    t = float(sys.argv[2]) if len(sys.argv) > 2 else 15.0
    print(f"{v} m3 at {t} C lifts {gross_lift_kg(v, t):.2f} kg")
    for temp in (-10, 0, 15, 30):
        print(f"  {temp:>4} C: {gross_lift_kg(1.0, temp):.3f} kg per m3")


if __name__ == "__main__":
    main()
