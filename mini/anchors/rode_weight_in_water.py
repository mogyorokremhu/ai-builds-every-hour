"""Apparent weight of chain and rope rode underwater (buoyancy reduces the load on the bow)."""

SEAWATER_DENSITY = 1025.0


def weight_in_water(mass_kg: float, material_density: float) -> float:
    """Apparent weight in newtons of `mass_kg` of material submerged in seawater."""
    if mass_kg < 0 or material_density <= 0:
        raise ValueError("mass must be >= 0 and density > 0")
    volume = mass_kg / material_density
    return 9.81 * (mass_kg - volume * SEAWATER_DENSITY)


if __name__ == "__main__":
    chain = weight_in_water(10, 7850)
    nylon = weight_in_water(10, 1140)
    print(f"10 kg steel chain: {chain:.1f} N underwater (vs {9.81 * 10:.1f} N in air)")
    print(f"10 kg nylon rope: {nylon:.1f} N underwater")
    assert 85 < chain < 86 and 9 < nylon < 10
    assert weight_in_water(0, 7850) == 0
    print("ok")
