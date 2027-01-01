"""Force on each fork arm of a Y-frame slingshot for a given band pull and fork spread."""
import math


def arm_force(pull_force: float, spread_deg: float) -> float:
    """Each band pulls at half the spread angle from the pull axis; returns tension per band."""
    half = math.radians(spread_deg) / 2
    return pull_force / (2 * math.cos(half))


def fork_load(pull_force: float, spread_deg: float) -> tuple[float, float]:
    """(tension per band, sideways squeeze on the fork tips)."""
    t = arm_force(pull_force, spread_deg)
    return t, t * math.sin(math.radians(spread_deg) / 2)


if __name__ == "__main__":
    assert abs(arm_force(100, 0) - 50) < 1e-9
    assert arm_force(100, 90) > arm_force(100, 30)
    for s in (0, 30, 60, 90):
        t, side = fork_load(100, s)
        print(f"spread {s:3d} deg: band {t:6.1f} N, squeeze {side:5.1f} N")
