"""Check stitch-pattern repeats: how many stitches to cast on for a pattern."""
import sys


def cast_on(stitches_needed: int, repeat: int, edge: int = 2) -> int:
    """Smallest cast-on >= stitches_needed whose body is a multiple of `repeat`
    plus `edge` stitches at each side."""
    body = stitches_needed - 2 * edge
    reps = -(-max(body, repeat) // repeat)
    return reps * repeat + 2 * edge


if __name__ == "__main__":
    need = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    rep = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    print(f"cast on {cast_on(need, rep)} stitches for a {rep}-stitch repeat")
