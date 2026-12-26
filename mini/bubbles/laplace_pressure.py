"""Laplace pressure inside a soap bubble: dP = 4*gamma/r (two surfaces) vs a droplet 2*gamma/r."""
GAMMA_SOAP = 0.025  # N/m, typical soapy water


def bubble_excess_pressure(radius_m: float, gamma: float = GAMMA_SOAP) -> float:
    """Excess pressure (Pa) inside a soap bubble: it has an inner and an outer film."""
    return 4 * gamma / radius_m


def droplet_excess_pressure(radius_m: float, gamma: float = GAMMA_SOAP) -> float:
    """Excess pressure (Pa) inside a single-surface droplet."""
    return 2 * gamma / radius_m


if __name__ == "__main__":
    print(f"{'radius':>8} {'bubble Pa':>10} {'droplet Pa':>11}")
    for mm in (1, 5, 10, 25, 50):
        r = mm / 1000
        print(f"{mm:>6}mm {bubble_excess_pressure(r):>10.2f} {droplet_excess_pressure(r):>11.2f}")
