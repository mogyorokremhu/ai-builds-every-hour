"""Heater headroom: watts needed to hold temperature through a power-saving night or a cold room."""


def watts_needed(volume_l: float, room_c: float, target_c: float, watts_per_litre_degree: float = 0.04) -> float:
    """Heater watts to hold target above room temperature (rule of thumb ~0.04 W per litre per degree)."""
    return max(0.0, volume_l * (target_c - room_c) * watts_per_litre_degree)


def cooldown_hours(volume_l: float, room_c: float, start_c: float, tolerance_c: float = 2.0,
                   loss_per_hour_fraction: float = 0.02) -> float:
    """Hours until tank temperature falls tolerance_c after a heater failure (exponential approach to room)."""
    import math
    gap = start_c - room_c
    if gap <= tolerance_c:
        return 0.0
    return -math.log(1 - tolerance_c / gap) / loss_per_hour_fraction


def redundancy_plan(total_watts: float) -> tuple[float, float]:
    """Split into two heaters (e.g. 60/60) so one failure still keeps the tank from crashing."""
    half = total_watts * 0.6
    return half, half


if __name__ == "__main__":
    w = watts_needed(200, 18, 25)
    assert 55 < w < 57
    assert cooldown_hours(200, 18, 25) > 10
    assert redundancy_plan(100) == (60.0, 60.0)
    print(f"200 L at 25C in an 18C room: {w:.0f} W; falls 2C in {cooldown_hours(200, 18, 25):.1f} h unheated")
