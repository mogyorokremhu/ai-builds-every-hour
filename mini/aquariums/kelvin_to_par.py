"""Rough lamp conversion: lumens at a colour temperature to PAR photon flux for plants."""

# Approximate micromole-per-joule style factors: umol/s per lumen by lamp colour temperature.
FACTORS = {2700: 0.0105, 4000: 0.0140, 5000: 0.0155, 6500: 0.0170}


def factor(kelvin: int) -> float:
    """Linear interpolation of the PAR-per-lumen factor."""
    ks = sorted(FACTORS)
    if kelvin <= ks[0]:
        return FACTORS[ks[0]]
    if kelvin >= ks[-1]:
        return FACTORS[ks[-1]]
    for lo, hi in zip(ks, ks[1:]):
        if lo <= kelvin <= hi:
            f = (kelvin - lo) / (hi - lo)
            return FACTORS[lo] + f * (FACTORS[hi] - FACTORS[lo])
    raise AssertionError


def par_flux(lumens: float, kelvin: int) -> float:
    """Photon flux in umol/s."""
    return lumens * factor(kelvin)


def par_at_surface(lumens: float, kelvin: int, tank_area_m2: float, efficiency: float = 0.6) -> float:
    """umol/m2/s reaching the surface after fixture losses."""
    return par_flux(lumens, kelvin) * efficiency / tank_area_m2


if __name__ == "__main__":
    for k in (2700, 4500, 6500):
        print(k, f"{par_at_surface(3000, k, 0.36):.1f} umol/m2/s")
