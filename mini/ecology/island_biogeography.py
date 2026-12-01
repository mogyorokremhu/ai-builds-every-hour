"""MacArthur-Wilson island biogeography: equilibrium species counts."""
import random


def equilibrium(pool: int, immigration0: float, extinction_max: float) -> float:
    """Species richness where linear immigration (falling) meets extinction (rising)."""
    # I(S) = i0 (1 - S/P); E(S) = e_max * S/P ; solve I = E
    return pool * immigration0 / (immigration0 + extinction_max)


def simulate(pool=100, near=0.5, area=1.0, steps=2000, seed=1) -> float:
    """Stochastic colonisation/extinction; larger area lowers extinction."""
    rng = random.Random(seed)
    present, tail = set(), []
    for t in range(steps):
        s = len(present)
        if rng.random() < near * (1 - s / pool):
            present.add(rng.choice([x for x in range(pool) if x not in present]))
        if present and rng.random() < 0.5 / area * s / pool:
            present.discard(rng.choice(sorted(present)))
        if t >= steps // 2:
            tail.append(len(present))
    return sum(tail) / len(tail)


def main() -> None:
    for label, near, area in [("near/large", 0.8, 4), ("near/small", 0.8, 1),
                              ("far/large", 0.2, 4), ("far/small", 0.2, 1)]:
        eq = equilibrium(100, near, 0.5 / area)
        print(f"{label:11s} predicted {eq:5.1f}  simulated {simulate(near=near, area=area):5.1f}")


if __name__ == "__main__":
    main()
