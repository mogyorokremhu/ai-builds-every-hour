"""Hoop and axial fabric stress in a cylindrical envelope section from internal overpressure."""


def hoop_tension(overpressure_pa: float, radius_m: float) -> float:
    """Fabric line tension (N/m) around the circumference: p * r."""
    return overpressure_pa * radius_m


def axial_tension(overpressure_pa: float, radius_m: float) -> float:
    """Line tension (N/m) along the hull axis: p * r / 2."""
    return overpressure_pa * radius_m / 2


def safety_factor(fabric_strength_n_per_m: float, overpressure_pa: float, radius_m: float) -> float:
    return fabric_strength_n_per_m / hoop_tension(overpressure_pa, radius_m)


if __name__ == "__main__":
    p, r = 400.0, 7.5
    print(f"hoop {hoop_tension(p, r):.0f} N/m, axial {axial_tension(p, r):.0f} N/m")
    print(f"safety factor on 12000 N/m fabric: {safety_factor(12000, p, r):.1f}")
