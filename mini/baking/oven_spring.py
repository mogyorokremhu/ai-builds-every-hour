"""Convert oven temperatures and adjust for fan ovens and dark pans."""


def f_to_c(f: float) -> float:
    return (f - 32) * 5 / 9


def fan_adjust(c: float) -> float:
    """Fan ovens: reduce by about 20 C."""
    return c - 20


def dark_pan_adjust(c: float) -> float:
    """Dark metal pans: reduce by about 15 C."""
    return c - 15


if __name__ == "__main__":
    for f in (350, 400, 450):
        c = f_to_c(f)
        print(f"{f}F = {c:.0f}C, fan {fan_adjust(c):.0f}C, dark pan {dark_pan_adjust(c):.0f}C")
