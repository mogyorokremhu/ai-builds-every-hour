"""Row counter: which pattern row are you on, given total rows knitted and a repeat length."""
import sys


def pattern_row(total_rows: int, repeat: int, start: int = 1) -> int:
    """1-based row within the repeat after ``total_rows`` rows (starting at row ``start``)."""
    if repeat < 1:
        raise ValueError("repeat must be >= 1")
    return (total_rows - 1 + start - 1) % repeat + 1


def completed_repeats(total_rows: int, repeat: int) -> int:
    return total_rows // repeat


if __name__ == "__main__":
    total, rep = int(sys.argv[1]), int(sys.argv[2])
    print(f"row {total}: pattern row {pattern_row(total, rep)}/{rep}, "
          f"{completed_repeats(total, rep)} full repeats done")
