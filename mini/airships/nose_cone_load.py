"""Mooring nose-cone load: bending and force in the bow stiffening battens under a mast pull."""


def batten_force(cable_tension_n: float, n_battens: int, cone_half_angle_deg: float) -> float:
    """Compressive force per batten when the cable pulls along the axis."""
    import math
    if n_battens < 1 or not 0 < cone_half_angle_deg < 90:
        raise ValueError("bad battens or angle")
    return cable_tension_n / (n_battens * math.cos(math.radians(cone_half_angle_deg)))


def euler_buckling(e_pa: float, i_m4: float, length_m: float, k: float = 1.0) -> float:
    """Euler critical load (N) of a pinned batten."""
    import math
    return math.pi ** 2 * e_pa * i_m4 / (k * length_m) ** 2


def safety_factor(cable_tension_n: float, n_battens: int, half_angle_deg: float, e_pa: float, i_m4: float, length_m: float) -> float:
    return euler_buckling(e_pa, i_m4, length_m) / batten_force(cable_tension_n, n_battens, half_angle_deg)


if __name__ == "__main__":
    print(f"SF = {safety_factor(20000, 12, 20, 70e9, 4e-9, 3.0):.2f}")
