"""Gravel-vac siphon: flow rate from head height and hose size, and time to drain a water change."""
import math


def flow_l_per_min(hose_diameter_mm: float, head_cm: float, loss_factor: float = 0.5) -> float:
    """Torricelli flow through the hose, reduced by a friction loss factor."""
    area = math.pi * (hose_diameter_mm / 2000) ** 2  # m2
    v = math.sqrt(2 * 9.81 * head_cm / 100) * loss_factor
    return area * v * 1000 * 60


def drain_minutes(volume_l: float, hose_diameter_mm: float, head_cm: float) -> float:
    """Minutes to remove volume_l at a constant head."""
    return volume_l / flow_l_per_min(hose_diameter_mm, head_cm)


def head_needed(volume_l: float, minutes: float, hose_diameter_mm: float) -> float:
    """Head in cm needed to finish within the given time (flow scales with sqrt(head))."""
    base = flow_l_per_min(hose_diameter_mm, 1.0)
    need = volume_l / minutes
    return (need / base) ** 2


if __name__ == "__main__":
    print(f"{drain_minutes(30, 16, 60):.1f} min for 30 L, 16 mm hose, 60 cm head")
    print(f"{head_needed(30, 10, 16):.0f} cm head for 10 minutes")
