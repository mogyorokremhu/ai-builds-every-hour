"""Structural ridgeline: the fixed length (about 83% of hammock length) and resulting sag."""
import math


def ridgeline_cm(hammock_len_cm: float, ratio: float = 0.83) -> float:
    """Structural ridgeline length keeping a consistent sag regardless of tree spacing."""
    return round(hammock_len_cm * ratio, 1)


def sag_depth_cm(span_cm: float, cord_cm: float) -> float:
    """Approximate sag of a cord of length `cord_cm` hung between points `span_cm` apart."""
    if cord_cm <= span_cm:
        return 0.0
    return round(math.sqrt(3 / 8 * span_cm * (cord_cm - span_cm) * 2), 1)


if __name__ == "__main__":
    r = ridgeline_cm(300)
    print("ridgeline", r, "cm; sag over 4 m:", sag_depth_cm(400, 410))
