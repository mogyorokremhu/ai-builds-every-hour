"""Climb rate in a thermal: updraft minus the glider's sink while circling."""
import math


def bank_sink(sink_straight: float, bank_deg: float) -> float:
    """Sink grows by roughly 1/cos(bank)^1.5 in a steady turn."""
    return sink_straight / math.cos(math.radians(bank_deg)) ** 1.5


def climb_rate(updraft: float, sink_straight: float, bank_deg: float) -> float:
    return updraft - bank_sink(sink_straight, bank_deg)


def turn_radius(airspeed: float, bank_deg: float) -> float:
    return airspeed ** 2 / (9.81 * math.tan(math.radians(bank_deg)))


if __name__ == "__main__":
    for bank in (30, 40, 50):
        print(f"bank {bank}: radius {turn_radius(26, bank):.0f} m, climb {climb_rate(3.0, 0.7, bank):.2f} m/s")
