"""Extra string needed so a yo-yo can sleep without the knot dragging: slack fraction of the hand-to-floor drop.

Usage: python string_slack.py [drop_m] [slack_percent]
"""
import sys


def string_length(drop: float, slack_percent: float = 8.0) -> float:
    """Total string length: drop plus a slack margin (percent of drop)."""
    return drop * (1 + slack_percent / 100.0)


def trim_needed(current: float, drop: float, slack_percent: float = 8.0) -> float:
    """Centimetres-free helper: metres to cut (positive) or add (negative)."""
    return current - string_length(drop, slack_percent)


if __name__ == "__main__":
    drop = float(sys.argv[1]) if len(sys.argv) > 1 else 0.9
    s = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    print(f"string {string_length(drop, s):.3f} m; from 1.05 m cut {trim_needed(1.05, drop, s):.3f} m")
