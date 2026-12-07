"""Roche limit for a fluid satellite: d = 2.44 * R * (rho_M / rho_m)^(1/3)."""
import sys

BODIES = {  # name: (radius km, density kg/m3)
    "earth": (6371, 5514), "jupiter": (69911, 1326), "saturn": (58232, 687),
    "sun": (695700, 1408), "moon": (1737, 3344), "mars": (3390, 3934),
}


def roche_km(primary: str, satellite_density: float) -> float:
    r, rho = BODIES[primary]
    return 2.44 * r * (rho / satellite_density) ** (1 / 3)


if __name__ == "__main__":
    for name in BODIES:
        for dens, label in ((917, "icy"), (3000, "rocky")):
            print(f"{name:8s} {label:6s} Roche limit ~ {roche_km(name, dens):10.0f} km")
    if len(sys.argv) == 3:
        print(roche_km(sys.argv[1], float(sys.argv[2])))
