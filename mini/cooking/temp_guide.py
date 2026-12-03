"""Oven temperature conversion with gas marks and doneness targets."""
GAS = [(275, 1), (300, 2), (325, 3), (350, 4), (375, 5), (400, 6), (425, 7), (450, 8), (475, 9)]
MEAT_C = {"chicken": 74, "beef medium-rare": 57, "pork": 63, "fish": 63, "lamb medium": 63}


def f_to_c(f: float) -> float:
    return (f - 32) * 5 / 9


def c_to_f(c: float) -> float:
    return c * 9 / 5 + 32


def gas_mark(f: float) -> int:
    """Nearest gas mark for a Fahrenheit oven temperature (0 below 275F)."""
    if f < 275:
        return 0
    return min(GAS, key=lambda g: abs(g[0] - f))[1]


if __name__ == "__main__":
    for f in (250, 350, 425):
        print(f"{f}F = {f_to_c(f):.0f}C, gas {gas_mark(f)}")
    for m, c in MEAT_C.items():
        print(f"{m}: {c}C / {c_to_f(c):.0f}F")
