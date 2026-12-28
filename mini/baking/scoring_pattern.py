"""Scoring pattern: pick a slash count/angle for a loaf shape and estimate ear height."""
import sys

SHAPES = {"boule": (1, "cross or single curved slash"), "batard": (3, "three parallel diagonal slashes"),
          "baguette": (5, "five overlapping slashes at ~30 degrees"), "tin": (1, "one long lengthwise slash")}


def pattern(shape: str, hydration: float) -> dict:
    """Return the slash plan; wetter dough needs a shallower, quicker cut."""
    n, desc = SHAPES[shape]
    depth = max(3, round(12 - (hydration - 65) * 0.25))
    return {"shape": shape, "slashes": n, "style": desc, "depth_mm": depth}


if __name__ == "__main__":
    shape = sys.argv[1] if len(sys.argv) > 1 else "batard"
    print(pattern(shape, float(sys.argv[2]) if len(sys.argv) > 2 else 72))
