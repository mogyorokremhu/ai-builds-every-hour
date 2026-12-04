"""Heel-flap row counts for a top-down sock."""
import sys


def heel(stitches: int) -> dict[str, int]:
    flap = stitches // 2
    return {"flap_stitches": flap, "flap_rows": flap, "gusset_pick_up": flap // 2 + 1,
            "turn_third": flap // 3}


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    for k, v in heel(n).items():
        print(f"{k}: {v}")
