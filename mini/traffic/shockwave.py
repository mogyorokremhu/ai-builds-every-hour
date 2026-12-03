"""Traffic shockwave speed from the Lighthill-Whitham-Richards model (Greenshields flux)."""


def flow(k: float, vf: float = 100.0, kj: float = 150.0) -> float:
    """Greenshields flow q = vf * k * (1 - k/kj), veh/h for density k veh/km."""
    return vf * k * (1 - k / kj)


def shock_speed(k1: float, k2: float, vf: float = 100.0, kj: float = 150.0) -> float:
    """Speed (km/h) of the boundary between densities k1 (upstream) and k2 (downstream)."""
    if k1 == k2:
        raise ValueError("densities must differ")
    return (flow(k2, vf, kj) - flow(k1, vf, kj)) / (k2 - k1)


if __name__ == "__main__":
    print("free flow (30) meets queue (120):", round(shock_speed(30, 120), 1), "km/h")
    print("queue (120) discharges to (60):", round(shock_speed(120, 60), 1), "km/h")
