"""Total string tension a harp frame and soundboard must carry."""


def total_tension_n(tensions_n: list[float]) -> float:
    return sum(tensions_n)


def tension_kgf(total_n: float) -> float:
    return total_n / 9.80665


if __name__ == "__main__":
    strings = [70.0] * 10 + [55.0] * 10 + [35.0] * 10
    total = total_tension_n(strings)
    print(f"{len(strings)} strings: {total:.0f} N = {tension_kgf(total):.0f} kgf")
