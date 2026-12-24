"""Chandrasekhar limit and what happens to a stellar core of a given mass. Standard library only."""

CHANDRASEKHAR = 1.44   # solar masses, non-rotating white dwarf
TOV_LIMIT = 2.2        # rough neutron-star upper bound, solar masses


def core_fate(core_mass: float) -> str:
    """Fate of a collapsing/degenerate remnant core, in solar masses."""
    if core_mass <= 0:
        raise ValueError("mass must be positive")
    if core_mass < CHANDRASEKHAR:
        return "white dwarf (electron degeneracy holds)"
    if core_mass < TOV_LIMIT:
        return "neutron star (neutron degeneracy holds)"
    return "black hole (no known pressure holds)"


def wd_radius_km(mass: float) -> float:
    """Approximate white-dwarf radius: R shrinks as M^(-1/3) and vanishes at the limit."""
    if not 0 < mass < CHANDRASEKHAR:
        raise ValueError("mass must be below the Chandrasekhar limit")
    return 7000 * mass ** (-1 / 3) * (1 - (mass / CHANDRASEKHAR) ** (4 / 3)) ** 0.5


if __name__ == "__main__":
    for m in (0.6, 1.2, 1.44, 1.9, 3.0):
        print(f"{m:4.2f} Msun -> {core_fate(m)}")
    for m in (0.4, 0.8, 1.2, 1.4):
        print(f"WD {m} Msun radius ~ {wd_radius_km(m):6.0f} km")
    assert core_fate(0.6).startswith("white") and core_fate(1.9).startswith("neutron") and core_fate(5).startswith("black")
    assert wd_radius_km(1.4) < wd_radius_km(0.6)
    print("ok")
