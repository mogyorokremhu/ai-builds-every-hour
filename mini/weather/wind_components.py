"""Split a wind (speed, meteorological direction) into u/v components and back."""
import math


def to_uv(speed: float, from_deg: float) -> tuple[float, float]:
    r = math.radians(from_deg)
    return -speed * math.sin(r), -speed * math.cos(r)


def from_uv(u: float, v: float) -> tuple[float, float]:
    return math.hypot(u, v), (math.degrees(math.atan2(-u, -v)) + 360) % 360


if __name__ == "__main__":
    u, v = to_uv(10, 270)
    print(round(u, 2), round(v, 2))
    s, d = from_uv(u, v)
    assert abs(s - 10) < 1e-9 and abs(d - 270) < 1e-9
