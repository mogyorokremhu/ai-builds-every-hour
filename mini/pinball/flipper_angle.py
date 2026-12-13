"""Where does a ball go after hitting a flipper? Reflect a velocity off an angled bar."""
import math


def reflect(vx: float, vy: float, bar_deg: float) -> tuple[float, float]:
    """Reflect velocity (vx, vy) off a bar tilted bar_deg degrees from horizontal."""
    a = math.radians(bar_deg)
    nx, ny = -math.sin(a), math.cos(a)  # unit normal of the bar
    dot = vx * nx + vy * ny
    return vx - 2 * dot * nx, vy - 2 * dot * ny


def launch_angle(vx: float, vy: float) -> float:
    """Direction of travel in degrees (0 = right, 90 = up)."""
    return math.degrees(math.atan2(vy, vx))


if __name__ == "__main__":
    rx, ry = reflect(0, -5, 0)  # ball falling straight onto a flat bar
    assert abs(rx) < 1e-9 and abs(ry - 5) < 1e-9
    rx, ry = reflect(0, -5, 30)  # tilted flipper kicks it sideways
    assert abs(math.hypot(rx, ry) - 5) < 1e-9  # speed is preserved
    for deg in (-30, 0, 30):
        x, y = reflect(0, -5, deg)
        print(f"flipper {deg:+3d} deg -> ball leaves at {launch_angle(x, y):6.1f} deg")
    print("ok")
