"""Spin-rate decay from air drag during flight."""
import math


def spin_after(spin0_rps: float, t: float, tau: float = 6.0) -> float:
    """Exponential decay with time constant tau seconds."""
    return spin0_rps * math.exp(-t / tau)


if __name__ == "__main__":
    for t in range(0, 7, 2):
        print(f"t={t}s spin={spin_after(12, t):.2f} rev/s")
