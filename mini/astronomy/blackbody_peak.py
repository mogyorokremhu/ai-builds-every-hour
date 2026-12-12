"""Wien's law and Stefan-Boltzmann luminosity for stars of given temperature."""
import math

WIEN_B = 2.897771955e-3  # m*K
SIGMA = 5.670374419e-8   # W/m^2/K^4
R_SUN, L_SUN = 6.957e8, 3.828e26


def peak_nm(temp_k: float) -> float:
    return WIEN_B / temp_k * 1e9


def luminosity_solar(radius_solar: float, temp_k: float) -> float:
    area = 4 * math.pi * (radius_solar * R_SUN) ** 2
    return SIGMA * area * temp_k ** 4 / L_SUN


def colour(temp_k: float) -> str:
    for limit, name in [(3700, "red"), (5200, "orange"), (6000, "yellow"), (7500, "white"), (1e9, "blue-white")]:
        if temp_k < limit:
            return name
    return "blue-white"


if __name__ == "__main__":
    assert 495 < peak_nm(5772) < 510
    assert abs(luminosity_solar(1, 5772) - 1) < 0.01
    for n, r, t in [("Sun", 1, 5772), ("Sirius A", 1.71, 9940), ("Betelgeuse", 764, 3600), ("Proxima", 0.154, 3042)]:
        print(f"{n:11} peak {peak_nm(t):6.0f} nm  L={luminosity_solar(r, t):10.4g} Lsun  {colour(t)}")
