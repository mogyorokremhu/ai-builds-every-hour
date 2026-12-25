"""Check overturning stability of a tower crane against its counterweight."""
import argparse

G = 9.81


def stability_ratio(load: float, radius: float, cw_mass: float, cw_arm: float,
                    jib_mass: float = 4000.0, jib_arm: float = 20.0) -> float:
    """Restoring moment / overturning moment about the tower (>1 means stable; wind ignored)."""
    over = (load * radius + jib_mass * jib_arm) * G
    rest = cw_mass * cw_arm * G
    if over <= 0:
        raise ValueError("no overturning moment")
    return rest / over


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--load", type=float, default=3000.0)
    p.add_argument("--radius", type=float, default=30.0)
    p.add_argument("--cw", type=float, default=15000.0, help="counterweight kg")
    p.add_argument("--arm", type=float, default=12.0, help="counterweight arm m")
    a = p.parse_args()
    r = stability_ratio(a.load, a.radius, a.cw, a.arm)
    print(f"Stability ratio {r:.2f} ({'OK' if r >= 1.15 else 'UNSAFE'})")


if __name__ == "__main__":
    main()
