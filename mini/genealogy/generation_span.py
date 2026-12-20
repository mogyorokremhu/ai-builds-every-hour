"""Estimate how many ancestors/years back a family line reaches, and years per generation."""
import sys


def generations_back(years: float, gen_length: float = 30.0) -> float:
    return years / gen_length


def ancestors_at(gen: int) -> int:
    return 2 ** gen


def mean_generation_length(birth_years: list[int]) -> float:
    """Average gap between consecutive birth years in one direct line (oldest first)."""
    ys = sorted(birth_years)
    gaps = [b - a for a, b in zip(ys, ys[1:])]
    if not gaps:
        raise ValueError("need at least two birth years")
    return sum(gaps) / len(gaps)


if __name__ == "__main__":
    line = [1852, 1881, 1908, 1935, 1962, 1990]
    g = mean_generation_length(line)
    print(f"mean generation: {g:.1f} years")
    for years in (100, 250, 500, 1000):
        n = round(generations_back(years, g))
        print(f"{years:5d} years ~ {n:2d} generations, up to {ancestors_at(n):,} slots")
    if len(sys.argv) > 1:
        print(mean_generation_length([int(x) for x in sys.argv[1:]]))
