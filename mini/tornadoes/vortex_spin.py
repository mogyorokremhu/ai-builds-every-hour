"""Angular momentum conservation: a funnel that narrows spins faster (v * r stays constant)."""


def tangential_speed(v0: float, r0: float, r: float) -> float:
    return v0 * r0 / r


if __name__ == "__main__":
    assert tangential_speed(10, 100, 100) == 10
    assert tangential_speed(10, 100, 50) == 20
    for r in (200, 100, 50, 25):
        print(f"radius {r:3d} m -> {tangential_speed(10, 200, r):.1f} m/s")
