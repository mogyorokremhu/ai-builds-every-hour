"""Temperature at each bench height: heat stratifies roughly 3 C per 10 cm."""


def bench_temp(height_cm: float, ceiling_temp_c: float = 90.0,
               ceiling_cm: float = 210.0) -> float:
    """Estimated air temperature at a given height above the floor."""
    return round(ceiling_temp_c - 0.3 * (ceiling_cm - height_cm), 1)


if __name__ == "__main__":
    for name, h in (("floor", 20), ("lower bench", 110), ("upper bench", 160), ("ceiling", 210)):
        print(f"{name:12} {h:4} cm  {bench_temp(h):5.1f} C")
