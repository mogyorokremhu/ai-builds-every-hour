"""Anchor watch: raise an alarm radius from the swing circle plus a GPS error margin."""


def alarm_radius(rode_m: float, depth_m: float, boat_len_m: float, gps_error_m: float = 5.0) -> float:
    """Horizontal reach of a taut rode (pythagoras) plus boat length plus GPS margin."""
    horizontal = max(rode_m ** 2 - depth_m ** 2, 0.0) ** 0.5
    return horizontal + boat_len_m + gps_error_m


def main() -> None:
    for rode in (30, 45, 60):
        print(f"{rode} m rode in 6 m depth, 10 m boat: alarm at {alarm_radius(rode, 6, 10):5.1f} m")


if __name__ == "__main__":
    main()
