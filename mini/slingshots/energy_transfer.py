"""Fraction of band energy that ends up as pebble kinetic energy."""


def band_energy(k: float, stretch: float) -> float:
    return 0.5 * k * stretch * stretch


def pebble_energy(mass: float, speed: float) -> float:
    return 0.5 * mass * speed * speed


def efficiency(k: float, stretch: float, mass: float, speed: float) -> float:
    return pebble_energy(mass, speed) / band_energy(k, stretch)


if __name__ == "__main__":
    e = efficiency(k=400, stretch=0.4, mass=0.02, speed=40)
    assert 0 < e < 1
    print(f"band {band_energy(400, 0.4):.1f} J, pebble {pebble_energy(0.02, 40):.1f} J, efficiency {e:.0%}")
