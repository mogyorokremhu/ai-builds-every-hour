"""Spring plunger physics: pull-back distance to launch speed and rise height up the lane."""
import math


def launch_speed(pull: float, k: float = 400.0, mass: float = 0.08) -> float:
    """Speed (m/s) from a spring of constant k (N/m) compressed by pull metres: v = x*sqrt(k/m)."""
    return pull * math.sqrt(k / mass)


def rise_height(speed: float, tilt_deg: float = 6.5, g: float = 9.81) -> float:
    """Distance (m) the ball travels up a table tilted tilt_deg before stopping."""
    return speed ** 2 / (2 * g * math.sin(math.radians(tilt_deg)))


if __name__ == "__main__":
    assert launch_speed(0) == 0
    assert abs(launch_speed(0.04) - 0.04 * math.sqrt(5000)) < 1e-9
    assert launch_speed(0.06) > launch_speed(0.03)
    for cm in (2, 4, 6):
        v = launch_speed(cm / 100)
        print(f"pull {cm} cm: {v:4.2f} m/s, rises {rise_height(v):5.2f} m")
    print("ok")
