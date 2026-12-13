"""Jensen wake model: wind speed behind a turbine and the loss for downstream turbines."""
import math


def wake_speed(v0: float, distance_m: float, rotor_d: float, ct: float = 0.8, k: float = 0.05) -> float:
    """Wind speed at `distance_m` downstream (top-hat Jensen model)."""
    if distance_m <= 0:
        return v0
    deficit = (1 - math.sqrt(1 - ct)) / (1 + 2 * k * distance_m / rotor_d) ** 2
    return v0 * (1 - deficit)


def power_loss(distance_diameters: float, rotor_d: float = 80.0) -> float:
    """Fractional power lost by a turbine standing N rotor diameters behind another."""
    v = wake_speed(10.0, distance_diameters * rotor_d, rotor_d)
    return 1 - (v / 10.0) ** 3


if __name__ == "__main__":
    for n in (3, 5, 7, 10):
        print(f"{n:>2} D spacing: {power_loss(n):.1%} power loss")
