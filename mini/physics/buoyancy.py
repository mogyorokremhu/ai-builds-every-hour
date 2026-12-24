"""Archimedes' principle: does it float, and how deep does it sink?"""

WATER = 1000.0  # kg/m^3


def sink_fraction(object_density: float, fluid_density: float = WATER) -> float:
    """Fraction of the volume submerged when floating (1.0 means it sinks)."""
    return min(1.0, object_density / fluid_density)


def buoyant_force(volume_m3: float, fluid_density: float = WATER, g: float = 9.81) -> float:
    """Force (N) on a fully submerged volume."""
    return fluid_density * volume_m3 * g


def main() -> None:
    for name, rho in (("pine", 500), ("ice", 917), ("oak", 750), ("steel", 7850), ("cork", 240)):
        f = sink_fraction(rho)
        state = "sinks" if f >= 1 else f"floats, {f:.0%} under"
        print(f"{name:6s} {rho:5d} kg/m3: {state}")
    print(f"1 L fully submerged: {buoyant_force(0.001):.2f} N up")


if __name__ == "__main__":
    main()
