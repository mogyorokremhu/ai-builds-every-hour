"""Rung layout for a ladder: count, positions and total weight of a wooden ladder."""


def rung_positions(length: float, spacing: float = 0.30, first: float = 0.30) -> list[float]:
    out, p = [], first
    while p <= length - 0.20:
        out.append(round(p, 3))
        p += spacing
    return out


def ladder_mass(length: float, rail_kg_per_m: float = 0.9, rung_kg: float = 0.25, spacing: float = 0.30) -> float:
    return 2 * length * rail_kg_per_m + len(rung_positions(length, spacing)) * rung_kg


if __name__ == "__main__":
    for L in (2.4, 3.6, 4.8):
        r = rung_positions(L)
        print(f"{L} m: {len(r)} rungs, top at {r[-1]} m, mass {ladder_mass(L):.1f} kg")
