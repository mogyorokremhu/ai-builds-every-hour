"""Energy in a skate bowl: speed at the bottom after dropping in from a height."""
import math

G = 9.81


def bottom_speed(drop_m: float, friction_loss: float = 0.0) -> float:
    """Speed (m/s) at the bottom; friction_loss is the fraction of energy lost (0-1)."""
    return math.sqrt(2 * G * drop_m * (1 - friction_loss))


def pump_gain(speed: float, pumps: int, gain: float = 0.05) -> float:
    """Speed after a number of pumps, each adding `gain` of current speed."""
    return speed * (1 + gain) ** pumps


if __name__ == "__main__":
    v = bottom_speed(1.8, 0.1)
    print(f"drop-in speed {v:.2f} m/s; after 4 pumps {pump_gain(v, 4):.2f} m/s")
