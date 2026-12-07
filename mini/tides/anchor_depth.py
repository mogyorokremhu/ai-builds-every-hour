"""Anchoring: how much water will be under the keel, and how much scope to lay out at low water.

Run: python anchor_depth.py [charted_depth tide_height_now low_tide_height draught]
"""
import sys


def depth_now(charted: float, tide_now: float) -> float:
    """Actual depth of water = charted depth + current tide height."""
    return charted + tide_now


def min_depth(charted: float, low_tide: float) -> float:
    """Shallowest the spot will get (at the predicted low)."""
    return charted + low_tide


def scope_needed(depth_at_high: float, bow_height: float = 1.0, ratio: int = 5) -> float:
    """Anchor rode length for given scope ratio, measured from bow to seabed at high water."""
    return (depth_at_high + bow_height) * ratio


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    charted, now, low, draught = a if len(a) == 4 else (2.5, 1.9, 0.4, 1.6)
    d = depth_now(charted, now)
    print(f"depth now: {d:.1f} m, keel clearance {d - draught:.1f} m")
    m = min_depth(charted, low)
    print(f"depth at low water: {m:.1f} m -> {'will ground!' if m < draught else 'clear'}")
    print(f"rode to pay out at 5:1: {scope_needed(d):.1f} m")
