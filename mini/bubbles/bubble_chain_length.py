"""Total surface area and film mass for a chain of n equal bubbles versus one merged bubble."""
import math

RHO = 1000.0  # kg/m^3


def chain_area(n: int, r: float) -> float:
    return n * 8 * math.pi * r ** 2  # two surfaces per bubble


def merged_area(n: int, r: float) -> float:
    """One bubble enclosing the same air volume."""
    big = r * n ** (1 / 3)
    return 8 * math.pi * big ** 2


def film_mass(area: float, thickness_um: float = 1.0) -> float:
    return area / 2 * thickness_um * 1e-6 * RHO


if __name__ == "__main__":
    for n in (1, 4, 8):
        print(f"n={n}: chain {chain_area(n, 0.01):.4f} m^2, merged {merged_area(n, 0.01):.4f} m^2, "
              f"film {film_mass(chain_area(n, 0.01)) * 1000:.3f} g")
    assert chain_area(8, 0.01) > merged_area(8, 0.01)
