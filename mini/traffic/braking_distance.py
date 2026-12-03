"""Stopping distance = reaction distance + braking distance."""


def stopping_distance(speed_kmh: float, reaction_s: float = 1.5, mu: float = 0.7, g: float = 9.81) -> float:
    """Metres needed to stop from speed_kmh on a road with friction coefficient mu."""
    v = speed_kmh / 3.6
    return v * reaction_s + v * v / (2 * mu * g)


if __name__ == "__main__":
    for kmh in (30, 50, 70, 90, 110, 130):
        print(f"{kmh:3d} km/h dry {stopping_distance(kmh):6.1f} m   wet {stopping_distance(kmh, mu=0.4):6.1f} m")
