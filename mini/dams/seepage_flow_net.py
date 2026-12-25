"""Seepage under a dam from a flow net (Darcy): q = k * H * Nf / Nd."""
import argparse


def seepage(k: float, head: float, flow_channels: int, drops: int, length: float = 1.0) -> float:
    """Discharge (m^3/s) through a flow net for a dam of the given length."""
    if drops <= 0:
        raise ValueError("drops must be positive")
    return k * head * flow_channels / drops * length


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--k", type=float, default=1e-5, help="permeability m/s")
    p.add_argument("--head", type=float, default=12.0, help="head loss m")
    p.add_argument("--nf", type=int, default=4)
    p.add_argument("--nd", type=int, default=12)
    p.add_argument("--length", type=float, default=100.0)
    a = p.parse_args()
    q = seepage(a.k, a.head, a.nf, a.nd, a.length)
    print(f"Seepage: {q:.6f} m^3/s ({q * 86400:.2f} m^3/day)")


if __name__ == "__main__":
    main()
