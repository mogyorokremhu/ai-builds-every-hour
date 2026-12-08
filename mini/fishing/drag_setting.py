"""Reel drag setting: classic rule is ~25-33% of line test, measured with a scale."""
def drag_setting(test_lb: float, fraction: float = 0.3) -> float:
    return round(test_lb * fraction, 1)

def spool_correction(spool_fill: float) -> float:
    """Drag effectively rises as the spool empties; returns the multiplier for fill 1.0 (full) .. 0.2."""
    return round(1 + (1 - max(0.2, min(1.0, spool_fill))) * 0.35, 2)

if __name__ == "__main__":
    for lb in (8, 12, 20, 50):
        print(f"{lb:>3} lb line: drag {drag_setting(lb)} lb (strike), {drag_setting(lb, .25)} lb (light)")
    for f in (1.0, 0.6, 0.3):
        print(f"spool {int(f*100):>3}% full: drag x{spool_correction(f)}")
