"""Lifting condensation level (LCL) using Espy's rule and a dry-adiabat check."""
import sys

DRY_LAPSE = 9.8  # K per km, dry adiabatic


def lcl_m(temp_c: float, dew_c: float) -> float:
    """Espy's approximation: LCL height above ground in metres."""
    if dew_c > temp_c:
        raise ValueError("dew point cannot exceed temperature")
    return 125.0 * (temp_c - dew_c)


def lcl_temperature(temp_c: float, dew_c: float) -> float:
    """Parcel temperature (deg C) when it reaches the LCL."""
    return temp_c - DRY_LAPSE * lcl_m(temp_c, dew_c) / 1000.0


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 28.0
    d = float(sys.argv[2]) if len(sys.argv) > 2 else 14.0
    print(f"LCL {lcl_m(t, d):.0f} m, parcel temperature there {lcl_temperature(t, d):.1f} C")
