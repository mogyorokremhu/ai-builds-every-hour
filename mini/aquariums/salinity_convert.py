"""Convert between specific gravity, salinity (ppt) and conductivity for reef tanks."""
from __future__ import annotations


def sg_to_ppt(sg: float) -> float:
    """Approximate salinity in ppt from specific gravity at ~25 C."""
    return (sg - 1.0) * 1305.0 if sg > 1 else 0.0


def ppt_to_sg(ppt: float) -> float:
    """Specific gravity from salinity in ppt."""
    return 1.0 + ppt / 1305.0


def ppt_to_ms_cm(ppt: float) -> float:
    """Rough conductivity (mS/cm) for seawater-like salt at ~25 C."""
    return ppt * 1.5667


def classify(ppt: float) -> str:
    if ppt < 1:
        return "freshwater"
    if ppt < 30:
        return "brackish"
    if ppt <= 36:
        return "reef-range marine"
    return "too salty"


if __name__ == "__main__":
    for sg in (1.000, 1.010, 1.020, 1.025, 1.028):
        p = sg_to_ppt(sg)
        print(f"SG {sg:.3f} -> {p:5.1f} ppt, {ppt_to_ms_cm(p):5.1f} mS/cm, {classify(p)}")
