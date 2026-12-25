"""Flood pulse: how fast a streamway rises when surface rain drains into a cave (triangular hydrograph).

Run: python flood_pulse.py
"""


def flow_m3s(t_min: float, peak_m3s: float, rise_min: float, fall_min: float, base_m3s: float = 0.2) -> float:
    """Discharge at time t after rain starts: linear rise to the peak, then linear recession."""
    if t_min <= 0:
        return base_m3s
    if t_min <= rise_min:
        return base_m3s + (peak_m3s - base_m3s) * t_min / rise_min
    if t_min <= rise_min + fall_min:
        return peak_m3s - (peak_m3s - base_m3s) * (t_min - rise_min) / fall_min
    return base_m3s


def sump_time_min(volume_m3: float, peak_m3s: float, rise_min: float) -> float:
    """Minutes until inflow has filled a passage of the given volume (ramp phase only)."""
    t, filled = 0.0, 0.0
    while filled < volume_m3 and t < rise_min * 10:
        filled += flow_m3s(t, peak_m3s, rise_min, 120) * 60
        t += 1
    return t


if __name__ == "__main__":
    for t in (0, 30, 60, 120, 240):
        print(f"t={t:3d} min: {flow_m3s(t, 6.0, 60, 120):.2f} m3/s")
    print("1000 m3 passage floods after about", sump_time_min(1000, 6.0, 60), "min")
