"""Windlass power: pull needed to raise an anchor and the time to haul it at a given line speed."""


def haul_force_n(anchor_kg: float, chain_kg_per_m: float, depth_m: float, g: float = 9.81) -> float:
    """Weight of anchor plus hanging chain, ignoring buoyancy and boat motion."""
    return (anchor_kg + chain_kg_per_m * depth_m) * g


def haul_seconds(rode_m: float, speed_m_per_min: float = 20.0) -> float:
    """Time to recover the rode at the windlass speed."""
    return rode_m / speed_m_per_min * 60.0


def main() -> None:
    for depth in (5, 10, 20):
        print(f"{depth:2d} m: {haul_force_n(15, 2.2, depth):6.0f} N, {haul_seconds(depth * 5):5.0f} s")


if __name__ == "__main__":
    main()
