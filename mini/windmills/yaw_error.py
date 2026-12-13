"""Power lost when a rotor is yawed away from the wind: roughly cos^3 of the error angle."""
import math


def yaw_loss(error_deg: float) -> float:
    """Fraction of power lost at a yaw misalignment, using P ~ cos^3(error)."""
    return 1 - math.cos(math.radians(error_deg)) ** 3


def annual_loss_mwh(error_deg: float, annual_mwh: float = 5000.0) -> float:
    return annual_mwh * yaw_loss(error_deg)


if __name__ == "__main__":
    for e in (0, 5, 10, 20, 30):
        print(f"{e:>2} deg error: {yaw_loss(e):6.1%} loss, {annual_loss_mwh(e):7.1f} MWh/yr")
