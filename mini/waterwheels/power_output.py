"""Shaft power of a water wheel from flow, head and efficiency."""
G = 9.81
RHO = 1000.0

# Typical peak efficiencies by wheel type.
EFFICIENCY = {"undershot": 0.25, "breastshot": 0.50, "overshot": 0.70, "pitchback": 0.75}


def power_watts(flow_m3s: float, head_m: float, kind: str = "overshot") -> float:
    """P = eta * rho * g * Q * H."""
    return EFFICIENCY[kind] * RHO * G * flow_m3s * head_m


if __name__ == "__main__":
    for kind in EFFICIENCY:
        print(f"{kind:10s} 0.15 m3/s over 3 m -> {power_watts(0.15, 3.0, kind):7.1f} W")
