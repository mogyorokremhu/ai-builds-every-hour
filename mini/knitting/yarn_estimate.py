"""Rough yarn estimate for a rectangular stockinette piece."""
import sys


def yarn_metres(stitches: int, rows: int, cm_per_stitch: float = 0.45) -> float:
    """Each stitch uses roughly 3-4x its width in yarn; here 3.5x by default scale."""
    loop_len_cm = cm_per_stitch * 3.5 * 2
    return stitches * rows * loop_len_cm / 100


if __name__ == "__main__":
    s, r = int(sys.argv[1]), int(sys.argv[2])
    print(f"About {yarn_metres(s, r):.0f} m of yarn")
