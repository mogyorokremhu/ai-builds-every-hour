"""Gust factor and gust spread from a series of wind speed readings.

Usage: python gust_factor.py speed [speed ...]
"""
import sys


def gust_factor(speeds: list[float]) -> float:
    """Peak speed divided by mean speed."""
    return max(speeds) / (sum(speeds) / len(speeds))


def gust_spread(speeds: list[float]) -> float:
    """Peak minus lull."""
    return max(speeds) - min(speeds)


def main() -> None:
    s = [float(x) for x in sys.argv[1:]] or [8, 10, 14, 9, 12, 17, 11]
    print(f"mean {sum(s) / len(s):.1f}, gust factor {gust_factor(s):.2f}, spread {gust_spread(s):.1f}")


if __name__ == "__main__":
    main()
