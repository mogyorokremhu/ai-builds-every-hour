"""Print a visible-range table for light heights against observer eye heights."""
import math


def range_nm(light_m: float, eye_m: float) -> float:
    """Geographic range in nautical miles: 2.03*(sqrt(h)+sqrt(eye))."""
    return 2.03 * (math.sqrt(light_m) + math.sqrt(eye_m))


def main() -> None:
    eyes = (2, 5, 10, 20)
    print("light m | " + " ".join(f"eye {e:>2}m" for e in eyes))
    for h in (10, 20, 40, 60, 100):
        print(f"{h:>7} | " + " ".join(f"{range_nm(h, e):7.1f}" for e in eyes))


if __name__ == "__main__":
    main()
