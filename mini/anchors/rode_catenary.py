"""Sag of an anchor rode: how much rode lies on the seabed for a given pull (catenary model)."""
import math


def catenary_parameter(horizontal_pull_n: float, rode_weight_n_per_m: float) -> float:
    """Catenary parameter a = H / w in metres."""
    return horizontal_pull_n / rode_weight_n_per_m


def lift_length(a: float, depth: float) -> float:
    """Length of rode lifted off the bottom, hanging from the bow `depth` m above the seabed."""
    return math.sqrt(depth * (depth + 2 * a))


def main() -> None:
    for pull in (200, 800, 2000):
        a = catenary_parameter(pull, 20.0)
        print(f"pull {pull:4d} N: lifted rode {lift_length(a, 6.0):5.1f} m (depth 6 m)")


if __name__ == "__main__":
    main()
