"""1D marble collisions with a coefficient of restitution e."""


def collide(m1: float, v1: float, m2: float, v2: float, e: float = 1.0):
    """Return post-collision velocities of two marbles on a line."""
    total = m1 + m2
    u1 = (m1 * v1 + m2 * v2 + m2 * e * (v2 - v1)) / total
    u2 = (m1 * v1 + m2 * v2 + m1 * e * (v1 - v2)) / total
    return u1, u2


if __name__ == "__main__":
    for e in (1.0, 0.8, 0.0):
        u1, u2 = collide(5, 2.0, 5, 0.0, e)
        ke0 = 0.5 * 5 * 4.0
        ke1 = 0.5 * 5 * (u1 ** 2 + u2 ** 2)
        print(f"e={e:.1f}: v1'={u1:.2f} v2'={u2:.2f} energy kept {100 * ke1 / ke0:.0f}%")
