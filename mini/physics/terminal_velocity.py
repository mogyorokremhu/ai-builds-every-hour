"""Terminal velocity of falling objects and the time to approach it (quadratic drag)."""
import math

RHO = 1.225  # air density kg/m3
G = 9.80665

OBJECTS = {  # name: (mass kg, drag coeff, area m2)
    "skydiver (belly)": (80, 1.0, 0.7),
    "skydiver (head down)": (80, 0.7, 0.18),
    "raindrop": (3e-5, 0.5, 7e-6),
    "tennis ball": (0.057, 0.55, 0.0034),
    "feather": (0.0005, 1.2, 0.002),
}


def terminal_velocity(m: float, cd: float, area: float) -> float:
    return math.sqrt(2 * m * G / (RHO * cd * area))


def speed_at(t: float, vt: float) -> float:
    """Speed after t seconds of falling from rest."""
    return vt * math.tanh(G * t / vt)


if __name__ == "__main__":
    for n, (m, cd, a) in OBJECTS.items():
        vt = terminal_velocity(m, cd, a)
        t95 = math.atanh(0.95) * vt / G
        print(f"{n:22} vt={vt:6.1f} m/s ({vt*3.6:6.0f} km/h)  95% after {t95:5.1f} s")
