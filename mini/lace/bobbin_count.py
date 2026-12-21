"""Bobbin lace thread budgeting: bobbins needed and thread length per bobbin."""
import sys


def bobbins_needed(pairs: int) -> int:
    """Each pair uses two bobbins."""
    if pairs < 1:
        raise ValueError("need at least one pair")
    return pairs * 2


def thread_per_bobbin(length_cm: float, take_up: float = 8.0, tail_cm: float = 30.0) -> float:
    """Thread to wind: finished length times a take-up factor plus a tail."""
    return round(length_cm * take_up + tail_cm, 1)


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    print(bobbins_needed(p), "bobbins,", thread_per_bobbin(60), "cm each")
