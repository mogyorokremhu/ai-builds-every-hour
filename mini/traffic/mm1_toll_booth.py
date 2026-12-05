"""M/M/1 toll booth: utilisation, mean queue length and mean wait."""


def mm1(arrival_per_min: float, service_per_min: float) -> dict:
    """Return rho, mean number in system, and mean time in system (min)."""
    if arrival_per_min >= service_per_min:
        raise ValueError("unstable queue: arrival rate must be below service rate")
    rho = arrival_per_min / service_per_min
    n = rho / (1 - rho)
    w = 1 / (service_per_min - arrival_per_min)
    return {"rho": rho, "n": n, "w": w}


if __name__ == "__main__":
    for lam in (2, 4, 5, 5.5):
        r = mm1(lam, 6)
        print(f"lambda={lam}/min: rho={r['rho']:.2f} cars in system={r['n']:.2f} time={r['w']:.2f} min")
