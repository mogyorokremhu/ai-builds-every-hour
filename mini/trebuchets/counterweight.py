"""Release speed of a hinged-counterweight trebuchet from energy conservation (idealised)."""
import math


def release_speed(m_cw: float, m_proj: float, drop: float, lift: float, eff: float = 0.5, g: float = 9.81) -> float:
    """Counterweight falls ``drop`` m, projectile rises ``lift`` m; ``eff`` of the net energy becomes projectile KE."""
    energy = eff * (m_cw * g * drop - m_proj * g * lift)
    return math.sqrt(max(2 * energy / m_proj, 0.0))


if __name__ == "__main__":
    for cw in (500, 1000, 2000):
        print(f"{cw:>4} kg counterweight -> {release_speed(cw, 5, 2.5, 3.0):5.1f} m/s")
