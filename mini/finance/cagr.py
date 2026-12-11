"""Compound annual growth rate from a start value, end value and number of years."""


def cagr(start: float, end: float, years: float) -> float:
    if start <= 0 or years <= 0:
        raise ValueError("start and years must be positive")
    return (end / start) ** (1 / years) - 1


if __name__ == "__main__":
    for start, end, years in [(1000, 2000, 10), (5000, 5500, 2), (100, 40, 5)]:
        print(f"{start} -> {end} over {years}y: {cagr(start, end, years):+.2%} per year")
