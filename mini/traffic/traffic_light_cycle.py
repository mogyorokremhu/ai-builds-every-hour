"""Uniform-delay model for a fixed-time traffic signal (Webster) and optimal cycle length."""


def uniform_delay(cycle: float, green: float, arrival: float, saturation: float) -> float:
    """Average delay per vehicle (s). arrival/saturation in veh/s."""
    x = min(1.0, arrival * cycle / (saturation * green))
    lam = green / cycle
    return 0.5 * cycle * (1 - lam) ** 2 / (1 - min(lam, 1.0) * x) if x < 1 or lam < 1 else float("inf")


def webster_cycle(lost_time: float, flow_ratio_sum: float) -> float:
    """Webster's optimum cycle: C = (1.5 L + 5) / (1 - Y)."""
    if flow_ratio_sum >= 1:
        raise ValueError("intersection oversaturated")
    return (1.5 * lost_time + 5) / (1 - flow_ratio_sum)


if __name__ == "__main__":
    c = webster_cycle(12, 0.7)
    print(f"Webster optimum cycle for L=12 s, Y=0.7: {c:.1f} s")
    for cycle in (40, 60, 80, 100, 120):
        g = (cycle - 12) / 2
        print(f"cycle {cycle:3d}s  delay {uniform_delay(cycle, g, 0.25, 0.9 * 1.0):6.1f} s")
