"""Total depth to use for scope: water depth plus tide rise plus bow height above the water."""

SCOPE = {"calm": 5, "normal": 7, "storm": 10}


def rode_needed(depth_m: float, bow_height_m: float, tide_rise_m: float, scope: int) -> float:
    """Rode to pay out so that scope:1 holds at high tide, measured from the bow roller."""
    return (depth_m + tide_rise_m + bow_height_m) * scope


def main() -> None:
    for name, ratio in SCOPE.items():
        print(f"{name:6s} 6 m depth, 1.2 m bow, 1.5 m tide: {rode_needed(6, 1.2, 1.5, ratio):5.1f} m")


if __name__ == "__main__":
    main()
