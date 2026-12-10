"""Stretch-and-fold schedule for bulk fermentation."""
import sys


def schedule(bulk_min: int = 240, interval: int = 30, folds: int = 4) -> list[int]:
    """Minutes (from mix) at which to fold; stops folding in the last third of bulk."""
    cutoff = bulk_min * 2 // 3
    return [t for t in range(interval, interval * folds + 1, interval) if t <= cutoff]


if __name__ == "__main__":
    bulk = int(sys.argv[1]) if len(sys.argv) > 1 else 240
    for i, t in enumerate(schedule(bulk), 1):
        print(f"fold {i}: at {t // 60}h{t % 60:02d}")
