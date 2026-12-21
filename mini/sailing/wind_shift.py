"""Header/lift detector: classify a wind shift on a tack from heading and wind direction change."""
import sys


def classify(old_wind: float, new_wind: float, tack: str = "starboard") -> str:
    """Return 'lift' or 'header' for a shift; wind directions are degrees true (where wind comes from)."""
    shift = (new_wind - old_wind + 180) % 360 - 180
    # On starboard tack a clockwise (veering) shift lifts; on port tack it heads.
    lifted = shift > 0 if tack == "starboard" else shift < 0
    return "no change" if shift == 0 else ("lift" if lifted else "header")


def main() -> None:
    old, new = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (220.0, 235.0)
    for tack in ("starboard", "port"):
        print(f"{old:g} -> {new:g} on {tack}: {classify(old, new, tack)}")


if __name__ == "__main__":
    main()
