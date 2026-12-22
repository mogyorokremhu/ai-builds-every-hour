"""Water hardness: convert between dGH, ppm (mg/L CaCO3), mmol/L and French degrees."""

PPM_PER_DGH = 17.848
PPM_PER_MMOL = 100.09
PPM_PER_DF = 10.0


def dgh_to_ppm(dgh: float) -> float:
    return dgh * PPM_PER_DGH


def ppm_to_dgh(ppm: float) -> float:
    return ppm / PPM_PER_DGH


def ppm_to_mmol(ppm: float) -> float:
    return ppm / PPM_PER_MMOL


def ppm_to_french(ppm: float) -> float:
    return ppm / PPM_PER_DF


def classify(dgh: float) -> str:
    """Rough hardness class for aquarium use."""
    if dgh < 4:
        return "soft"
    if dgh < 8:
        return "moderately soft"
    if dgh < 12:
        return "moderately hard"
    if dgh < 18:
        return "hard"
    return "very hard"


def blend_ro(tap_dgh: float, target_dgh: float) -> float:
    """Fraction of tap water in a tap/RO blend that reaches `target_dgh` (RO assumed 0 dGH)."""
    if tap_dgh <= 0:
        raise ValueError("tap water hardness must be positive")
    return max(0.0, min(1.0, target_dgh / tap_dgh))


if __name__ == "__main__":
    for d in (2, 6, 10, 15, 22):
        p = dgh_to_ppm(d)
        print(f"{d:>2} dGH = {p:6.1f} ppm = {ppm_to_mmol(p):.2f} mmol/L = {ppm_to_french(p):.1f} dF ({classify(d)})")
    print(f"Tap 14 dGH to 6 dGH: {blend_ro(14, 6) * 100:.0f}% tap, rest RO")
