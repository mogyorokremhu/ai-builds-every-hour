"""Chain differential hoist (Weston): two coaxial wheels of different radii give a huge advantage."""
from __future__ import annotations


def advantage(big_teeth: int, small_teeth: int) -> float:
    """Ideal advantage 2R / (R - r), using tooth counts in place of radii."""
    if small_teeth >= big_teeth or small_teeth < 1:
        raise ValueError("need 0 < small < big")
    return 2 * big_teeth / (big_teeth - small_teeth)


def lift_per_pull(big_teeth: int, small_teeth: int, pull_links: int) -> float:
    """Links of load lifted per `pull_links` of hand chain hauled."""
    return pull_links / advantage(big_teeth, small_teeth)


def self_locking(efficiency: float) -> bool:
    """A hoist holds its load with no brake when efficiency is at or below 50 percent."""
    return efficiency <= 0.5


if __name__ == "__main__":
    for big, small in ((12, 11), (14, 12), (20, 16)):
        a = advantage(big, small)
        print(f"{big}/{small} teeth: advantage {a:5.1f}, {lift_per_pull(big, small, 24):.2f} links per 24 pulled")
    print("holds load at 40% efficiency:", self_locking(0.4))
