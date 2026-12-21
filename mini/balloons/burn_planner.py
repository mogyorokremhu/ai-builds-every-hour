"""Propane budget for a flight, from heat lost through the envelope."""

PROPANE_MJ_PER_KG = 46.0


def heat_loss_kw(volume_m3: float, delta_t: float, u_value: float = 0.0035) -> float:
    """Crude envelope loss in kW: area from a sphere of that volume, nylon-ish U value (kW/m^2/K)."""
    radius = (3 * volume_m3 / (4 * 3.141592653589793)) ** (1 / 3)
    area = 4 * 3.141592653589793 * radius ** 2
    return area * u_value * delta_t


def propane_for_flight(volume_m3: float, delta_t: float, minutes: float, climb_mj: float = 400.0) -> float:
    """Propane in kg: steady loss over the flight plus a one-off climb burn."""
    mj = heat_loss_kw(volume_m3, delta_t) * minutes * 60 / 1000 + climb_mj
    return mj / PROPANE_MJ_PER_KG


if __name__ == "__main__":
    for minutes in (30, 60, 90):
        print(f"{minutes:>3} min flight: {propane_for_flight(2800, 80, minutes):5.1f} kg propane")
