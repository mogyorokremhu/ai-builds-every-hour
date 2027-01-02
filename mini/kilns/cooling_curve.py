"""Newton cooling of a kiln with the lid shut: T(t) = room + (T0 - room) * exp(-t / tau)."""
import math


def temperature_after(t_hours: float, t0: float = 1200, room: float = 20, tau_hours: float = 14) -> float:
    return room + (t0 - room) * math.exp(-t_hours / tau_hours)


def hours_to_reach(target: float, t0: float = 1200, room: float = 20, tau_hours: float = 14) -> float:
    return -tau_hours * math.log((target - room) / (t0 - room))


if __name__ == "__main__":
    print(f"after 12 h: {temperature_after(12):.0f} C")
    print(f"safe to open (60 C) after {hours_to_reach(60):.1f} h")
