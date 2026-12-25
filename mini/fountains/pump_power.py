"""Pump power needed to run a fountain: hydraulic power and electrical draw."""

RHO, G = 1000.0, 9.81


def hydraulic_watts(flow_lps: float, head_m: float) -> float:
    """Useful power = rho * g * Q * H, with the flow in litres per second."""
    return RHO * G * (flow_lps / 1000.0) * head_m


def electrical_watts(flow_lps: float, head_m: float, efficiency: float = 0.55) -> float:
    """Input power for a pump of the given overall efficiency."""
    return hydraulic_watts(flow_lps, head_m) / efficiency


def monthly_kwh(watts: float, hours_per_day: float = 10, days: int = 30) -> float:
    return watts * hours_per_day * days / 1000.0


if __name__ == "__main__":
    for q, h in ((0.5, 2), (2, 5), (8, 12)):
        w = electrical_watts(q, h)
        print(f"{q:4} L/s at {h:3} m head: {w:7.1f} W, {monthly_kwh(w):6.1f} kWh/month")
