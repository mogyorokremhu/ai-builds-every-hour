"""Ideal and van der Waals gas calculations (SI units: Pa, m^3, mol, K)."""
R = 8.314462618

VDW = {"N2": (0.1370, 3.87e-5), "CO2": (0.3640, 4.27e-5), "He": (0.00346, 2.38e-5), "H2O": (0.5536, 3.05e-5)}


def ideal_pressure(n: float, t: float, v: float) -> float:
    return n * R * t / v


def ideal_volume(n: float, t: float, p: float) -> float:
    return n * R * t / p


def vdw_pressure(n: float, t: float, v: float, a: float, b: float) -> float:
    """van der Waals: (P + a n^2/V^2)(V - n b) = n R T."""
    return n * R * t / (v - n * b) - a * n * n / (v * v)


def combined(p1: float, v1: float, t1: float, p2=None, v2=None, t2=None) -> float:
    """Combined gas law: solve for the single unknown (None) among p2, v2, t2."""
    k = p1 * v1 / t1
    if p2 is None:
        return k * t2 / v2
    if v2 is None:
        return k * t2 / p2
    return p2 * v2 / k


def main() -> None:
    n, t, v = 1.0, 300.0, 0.0010
    print(f"ideal P (1 mol, 300 K, 1 L): {ideal_pressure(n, t, v) / 1e5:.2f} bar")
    for gas, (a, b) in VDW.items():
        print(f"vdW {gas:<3}: {vdw_pressure(n, t, v, a, b) / 1e5:.2f} bar")
    print(f"STP molar volume: {ideal_volume(1, 273.15, 101325) * 1000:.2f} L")
    print(f"T after doubling P at fixed V: {combined(1e5, 1, 300, p2=2e5, v2=1):.0f} K")


if __name__ == "__main__":
    main()
