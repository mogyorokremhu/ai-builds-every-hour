"""Tatting: thread needed for rings and chains, using the common 'ring = 8x diameter' rule of thumb."""
import sys


def ring_thread_cm(diameter_cm: float, picots: int = 0, picot_cm: float = 0.5) -> float:
    """Thread for one ring: about eight times its finished diameter plus picot allowance."""
    if diameter_cm <= 0:
        raise ValueError("diameter must be positive")
    return round(diameter_cm * 8 + picots * picot_cm * 2, 1)


def chain_thread_cm(length_cm: float) -> float:
    """Thread for a chain: roughly five times the finished length."""
    return round(length_cm * 5, 1)


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    print("ring:", ring_thread_cm(d, picots=3), "cm; chain of 6 cm:", chain_thread_cm(6), "cm")
