"""Carbonate hardness (KH) buffering: how pH drifts as KH is consumed."""
import math


def ph_from_kh_co2(kh_dkh: float, co2_ppm: float) -> float:
    """Approximate pH from KH (degrees dKH) and dissolved CO2 (ppm)."""
    return 6.35 + math.log10(kh_dkh * 17.86 / co2_ppm)


def co2_for_ph(kh_dkh: float, ph: float) -> float:
    """CO2 (ppm) implied by a KH and pH reading."""
    return kh_dkh * 17.86 / 10 ** (ph - 6.35)


if __name__ == "__main__":
    for kh in (2, 4, 8):
        print(f"KH {kh}: pH {ph_from_kh_co2(kh, 15):.2f} at 15 ppm CO2")
    print(f"KH 4 at pH 6.8 -> {co2_for_ph(4, 6.8):.1f} ppm CO2")
