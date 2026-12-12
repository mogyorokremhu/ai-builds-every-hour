"""Linen thread needed to sew a book block with kettle stitch (running estimate)."""
import sys


def thread_cm(signatures: int, stations: int, spine_cm: float, tail_cm: float = 10.0) -> float:
    """Each signature: one pass along the spine plus a loop per station."""
    per_sig = spine_cm + stations * 1.5
    return round(signatures * per_sig + tail_cm * 2, 1)


if __name__ == "__main__":
    sigs = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    print(f"{sigs} signatures -> about {thread_cm(sigs, 4, 20.0)} cm of thread")
