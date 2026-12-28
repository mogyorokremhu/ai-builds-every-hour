"""Rode length from the scope ratio: scope = rode length / (depth + bow height)."""
import sys


def rode_length(depth_m: float, bow_height_m: float, scope: float) -> float:
    """Total rode to pay out for a given scope ratio."""
    return (depth_m + bow_height_m) * scope


def main() -> None:
    depth = float(sys.argv[1]) if len(sys.argv) > 1 else 6.0
    bow = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    for label, scope in (("calm", 5), ("normal", 7), ("storm", 10)):
        print(f"{label:>6} scope {scope:>2}:1 -> {rode_length(depth, bow, scope):6.1f} m of rode")


if __name__ == "__main__":
    main()
