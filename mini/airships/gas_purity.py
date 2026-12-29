"""Lifting-gas purity: lift lost as air leaks into a hydrogen or helium envelope."""
M_AIR, M_H2, M_HE = 28.96, 2.016, 4.003


def mixed_molar_mass(purity: float, gas_mass: float) -> float:
    """Molar mass (g/mol) of a gas/air mix, purity in [0,1]."""
    if not 0 <= purity <= 1:
        raise ValueError("purity in [0,1]")
    return purity * gas_mass + (1 - purity) * M_AIR


def lift_per_m3(purity: float, gas_mass: float, rho_air: float = 1.225) -> float:
    """Net lift in kg per m^3 of envelope."""
    return rho_air * (1 - mixed_molar_mass(purity, gas_mass) / M_AIR)


if __name__ == "__main__":
    for name, m in (("hydrogen", M_H2), ("helium", M_HE)):
        for p in (1.0, 0.98, 0.95, 0.9):
            print(f"{name} {p:.0%}: {lift_per_m3(p, m):.3f} kg/m3")
