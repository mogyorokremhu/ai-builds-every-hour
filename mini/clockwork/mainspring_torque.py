"""Mainspring torque and run time: torque falls as the spring unwinds, so power-reserve is limited."""


def torque_at(turns_left: float, full_turns: float, peak_torque: float) -> float:
    """Linear torque model (N*mm): peak when fully wound, zero when fully run down."""
    if not 0 <= turns_left <= full_turns:
        raise ValueError("turns_left must lie within 0..full_turns")
    return peak_torque * turns_left / full_turns


def usable_run_hours(full_turns: float, turns_per_hour: float, cutoff_fraction: float = 0.3) -> float:
    """Hours until torque drops below `cutoff_fraction` of peak (where timekeeping degrades)."""
    return full_turns * (1 - cutoff_fraction) / turns_per_hour


if __name__ == "__main__":
    for t in (8, 4, 1):
        print(f"{t} turns left -> {torque_at(t, 8, 12.0):.1f} N*mm")
    print("usable hours:", round(usable_run_hours(8, 0.2), 1))
