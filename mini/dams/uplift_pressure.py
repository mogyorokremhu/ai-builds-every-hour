"""Uplift force on a gravity dam base with a linear pressure drop (with optional drain)."""
import argparse

GAMMA_W = 9.81  # kN/m^3


def uplift(base: float, head_up: float, head_down: float, drain_factor: float = 0.0) -> float:
    """Uplift force per metre of dam (kN/m). drain_factor 0..1 cuts the heel pressure."""
    if not 0 <= drain_factor <= 1:
        raise ValueError("drain_factor must be in 0..1")
    heel = GAMMA_W * head_up
    toe = GAMMA_W * head_down
    heel_eff = heel - drain_factor * (heel - toe)
    return 0.5 * (heel_eff + toe) * base


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base", type=float, default=30.0)
    p.add_argument("--up", type=float, default=25.0)
    p.add_argument("--down", type=float, default=2.0)
    p.add_argument("--drain", type=float, default=0.0)
    a = p.parse_args()
    print(f"Uplift: {uplift(a.base, a.up, a.down, a.drain):.1f} kN/m")


if __name__ == "__main__":
    main()
