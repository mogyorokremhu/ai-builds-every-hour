"""Rough flow map: water speed decays with distance from a powerhead outlet (cone jet model)."""


def speed_at(outlet_cm_s: float, distance_cm: float, outlet_diameter_cm: float = 2.0) -> float:
    """Centreline jet speed falls roughly as 1/distance beyond a few outlet diameters."""
    core = 6 * outlet_diameter_cm
    if distance_cm <= core:
        return outlet_cm_s
    return outlet_cm_s * core / distance_cm


def dead_zone_start(outlet_cm_s: float, min_cm_s: float = 3.0, outlet_diameter_cm: float = 2.0) -> float:
    """Distance beyond which flow drops below the minimum useful speed."""
    core = 6 * outlet_diameter_cm
    return core * outlet_cm_s / min_cm_s if outlet_cm_s > min_cm_s else 0.0


def map_row(outlet_cm_s: float, length_cm: float, step_cm: float = 20.0) -> list[tuple[float, float]]:
    n = int(length_cm // step_cm)
    return [(i * step_cm, speed_at(outlet_cm_s, i * step_cm)) for i in range(n + 1)]


if __name__ == "__main__":
    row = map_row(60, 120)
    assert row[0][1] == 60 and row[-1][1] < row[1][1]
    assert abs(dead_zone_start(60) - 240) < 1e-9
    print("flow map:", ", ".join(f"{d:.0f}cm={v:.0f}" for d, v in row), f"| dead zone from {dead_zone_start(60):.0f} cm")
