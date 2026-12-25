"""Rough magma viscosity from silica content and temperature (Arrhenius-style toy model)."""
import math


def viscosity_pas(silica_pct: float, temp_c: float) -> float:
    """Pa*s. Calibrated toy: ~1e2 for basalt at 1200C, ~1e6+ for rhyolite at 800C."""
    base = 10 ** (2 + (silica_pct - 48) * 0.28)
    return base * math.exp(9000 * (1 / (temp_c + 273.15) - 1 / 1473.15))


def magma_type(silica_pct: float) -> str:
    if silica_pct < 52:
        return "basalt"
    if silica_pct < 63:
        return "andesite"
    return "rhyolite" if silica_pct >= 69 else "dacite"


if __name__ == "__main__":
    for s, t in ((48, 1200), (58, 1000), (66, 900), (72, 800)):
        print(f"{s}% SiO2 at {t}C ({magma_type(s):8s}): {viscosity_pas(s, t):12.3g} Pa*s")
    assert viscosity_pas(48, 1200) < viscosity_pas(72, 800)
    assert viscosity_pas(60, 900) > viscosity_pas(60, 1100)
    assert magma_type(50) == "basalt" and magma_type(70) == "rhyolite"
