"""Cover board dimensions from the book block, with the usual square (overhang)."""
import sys


def boards(block_w: float, block_h: float, square: float = 3.0, joint: float = 7.0):
    """Return (board_w, board_h) in mm: height gains 2 squares, width gains one square."""
    return round(block_w + square - 1, 1), round(block_h + 2 * square, 1), joint


if __name__ == "__main__":
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 148.0
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 210.0
    bw, bh, j = boards(w, h)
    print(f"boards {bw} x {bh} mm, joint gap {j} mm")
