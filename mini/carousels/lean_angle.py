"""Angle a hanging swing-chair or a rider leans outward on a spinning carousel."""
import math

G = 9.81


def lean_deg(radius: float, rpm: float) -> float:
    """Angle from vertical: tan(theta) = w^2 r / g."""
    w = 2 * math.pi * rpm / 60
    return math.degrees(math.atan(w * w * radius / G))


def chain_radius(base: float, chain: float, rpm: float, iters: int = 50) -> float:
    """Orbit radius of a swing seat whose chain of given length hangs from a ring of radius base."""
    r = base
    for _ in range(iters):
        theta = math.radians(lean_deg(r, rpm))
        r = base + chain * math.sin(theta)
    return r


if __name__ == "__main__":
    for rpm in (4, 8, 12, 16):
        print(f"{rpm:2} rpm: lean {lean_deg(4, rpm):5.1f} deg at r=4 m, swing orbit {chain_radius(3, 5, rpm):.2f} m")
