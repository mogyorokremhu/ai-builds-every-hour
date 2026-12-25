"""Estimate a crane lift cycle time: hoist, slew, trolley and lowering."""
import argparse


def cycle_time(height: float, angle_deg: float, trolley: float,
               hoist_speed: float = 1.0, slew_rpm: float = 0.6, trolley_speed: float = 0.8) -> float:
    """Seconds for one lift: hoist up and down, slew out (and back), trolley out and in."""
    hoist = 2 * height / hoist_speed
    slew = 2 * (angle_deg / 360.0) / slew_rpm * 60.0
    trol = 2 * trolley / trolley_speed
    return max(hoist, slew + trol) + 0.25 * min(hoist, slew + trol)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--height", type=float, default=40.0)
    p.add_argument("--angle", type=float, default=120.0)
    p.add_argument("--trolley", type=float, default=25.0)
    a = p.parse_args()
    t = cycle_time(a.height, a.angle, a.trolley)
    print(f"Cycle {t:.0f} s -> {3600 / t:.1f} lifts/hour")


if __name__ == "__main__":
    main()
