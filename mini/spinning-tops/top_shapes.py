"""Moment of inertia (about the spin axis) for simple top shapes of equal mass."""


def disc(m: float, r: float) -> float:
    return 0.5 * m * r * r


def ring(m: float, r: float) -> float:
    return m * r * r


def sphere(m: float, r: float) -> float:
    return 0.4 * m * r * r


def cone(m: float, r: float) -> float:
    return 0.3 * m * r * r


if __name__ == "__main__":
    m, r = 0.05, 0.03
    for name, f in (("ring", ring), ("disc", disc), ("cone", cone), ("sphere", sphere)):
        print(f"{name:7s} I = {f(m, r):.3e} kg*m^2")
