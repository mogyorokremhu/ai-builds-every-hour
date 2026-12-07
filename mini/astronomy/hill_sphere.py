"""Hill sphere radius: r = a * (1-e) * (m / 3M)^(1/3)."""

# name: (semi-major axis AU, eccentricity, planet mass / Sun mass)
PLANETS = {
    "mercury": (0.3871, 0.2056, 1.66e-7), "venus": (0.7233, 0.0068, 2.45e-6),
    "earth": (1.0, 0.0167, 3.003e-6), "mars": (1.5237, 0.0934, 3.23e-7),
    "jupiter": (5.2026, 0.0484, 9.546e-4), "saturn": (9.5549, 0.0539, 2.858e-4),
}
AU_KM = 149_597_870.7


def hill_km(name: str) -> float:
    a, e, m = PLANETS[name]
    return a * (1 - e) * AU_KM * (m / 3) ** (1 / 3)


if __name__ == "__main__":
    for n in PLANETS:
        print(f"{n:8s} Hill radius {hill_km(n):12,.0f} km")
