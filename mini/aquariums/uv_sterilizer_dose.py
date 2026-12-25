"""UV sterilizer sizing: contact time, flow and delivered dose (mJ/cm2)."""

TARGET_DOSE = {"algae": 30.0, "bacteria": 20.0, "parasites": 60.0, "virus": 100.0}


def delivered_dose(lamp_watts: float, flow_l_h: float, efficiency: float = 0.30, transmittance: float = 0.8) -> float:
    """Rough dose in mJ/cm2: UV-C output (W) over the flow, scaled by water clarity.

    Uses a calibration constant of 3.6e3 mJ per W*h/L for a typical single-pass chamber.
    """
    if flow_l_h <= 0:
        raise ValueError("flow must be positive")
    return lamp_watts * efficiency * transmittance * 3600 / flow_l_h * 0.8


def max_flow_for(target: str, lamp_watts: float, efficiency: float = 0.30, transmittance: float = 0.8) -> float:
    """Highest flow (L/h) that still reaches the target dose."""
    return lamp_watts * efficiency * transmittance * 3600 * 0.8 / TARGET_DOSE[target]


def lamp_life_left(hours_used: float, rated: float = 9000) -> float:
    """Fraction of useful lamp life remaining (output fades toward replacement time)."""
    return max(0.0, 1 - hours_used / rated)


if __name__ == "__main__":
    for tgt in TARGET_DOSE:
        print(f"{tgt:9s} needs flow <= {max_flow_for(tgt, 9):7.1f} L/h with a 9 W lamp")
    print("dose at 600 L/h:", round(delivered_dose(9, 600), 1), "mJ/cm2;", f"{lamp_life_left(7200):.0%} lamp life left")
