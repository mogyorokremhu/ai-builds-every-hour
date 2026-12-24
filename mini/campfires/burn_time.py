"""Estimate how long a campfire load of wood burns."""
from __future__ import annotations

# approximate burn rate in kg/hour for a medium open fire, and energy in MJ/kg (air-dry wood)
WOODS = {"oak": (2.2, 16.0), "birch": (2.6, 15.0), "pine": (3.4, 14.0), "willow": (3.6, 12.5)}


def burn_hours(kind: str, kilos: float) -> float:
    """Hours a pile of `kilos` of the given wood lasts."""
    rate, _ = WOODS[kind]
    return kilos / rate


def heat_output_kw(kind: str) -> float:
    """Approximate heat output in kW while burning."""
    rate, mj = WOODS[kind]
    return rate * mj / 3.6


if __name__ == "__main__":
    for k in WOODS:
        print(f"{k:7} 5 kg lasts {burn_hours(k, 5):.1f} h at {heat_output_kw(k):.1f} kW")
