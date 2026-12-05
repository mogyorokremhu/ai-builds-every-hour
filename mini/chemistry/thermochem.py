"""Reaction enthalpy, entropy and Gibbs energy from formation data (kJ/mol, J/mol/K).

    python thermochem.py
"""
# species: (dHf kJ/mol, S J/mol/K) at 298 K
DATA = {
    "CH4": (-74.8, 186.3), "O2": (0.0, 205.2), "CO2": (-393.5, 213.8),
    "H2O(l)": (-285.8, 70.0), "H2O(g)": (-241.8, 188.8), "H2": (0.0, 130.7),
    "N2": (0.0, 191.6), "NH3": (-46.1, 192.5), "C(s)": (0.0, 5.7), "CO": (-110.5, 197.7),
}


def reaction(reactants: dict[str, int], products: dict[str, int], t: float = 298.15):
    """Return (dH kJ, dS J/K, dG kJ) for a balanced reaction at temperature t (K)."""
    def tot(side, idx):
        return sum(n * DATA[s][idx] for s, n in side.items())
    dh = tot(products, 0) - tot(reactants, 0)
    ds = tot(products, 1) - tot(reactants, 1)
    return dh, ds, dh - t * ds / 1000


def crossover_temperature(dh: float, ds: float) -> float | None:
    """Temperature (K) where dG changes sign, or None if it never does."""
    if ds == 0:
        return None
    t = dh * 1000 / ds
    return t if t > 0 else None


if __name__ == "__main__":
    cases = {
        "CH4 + 2 O2 -> CO2 + 2 H2O(l)": ({"CH4": 1, "O2": 2}, {"CO2": 1, "H2O(l)": 2}),
        "N2 + 3 H2 -> 2 NH3": ({"N2": 1, "H2": 3}, {"NH3": 2}),
        "C(s) + H2O(g) -> CO + H2": ({"C(s)": 1, "H2O(g)": 1}, {"CO": 1, "H2": 1}),
    }
    for name, (r, p) in cases.items():
        dh, ds, dg = reaction(r, p)
        tc = crossover_temperature(dh, ds)
        print(f"{name}\n  dH={dh:8.1f} kJ  dS={ds:7.1f} J/K  dG={dg:8.1f} kJ  "
              f"{'spontaneous' if dg < 0 else 'non-spontaneous'}"
              + (f"  flips at {tc:.0f} K" if tc else ""))
