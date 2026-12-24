"""Curling: how far a stone travels, with and without sweeping.

Sweeping lowers the friction coefficient; distance = v^2 / (2 * mu * g).
"""
G = 9.81


def travel(speed: float, mu: float) -> float:
    """Distance in metres for release speed (m/s) and friction coefficient."""
    return speed ** 2 / (2 * mu * G)


if __name__ == "__main__":
    for v in (1.8, 2.0, 2.2):
        print(f"{v} m/s: unswept {travel(v, 0.0125):5.1f} m, swept {travel(v, 0.0095):5.1f} m")
