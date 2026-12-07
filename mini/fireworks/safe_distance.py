"""Rough safety distance estimate by shell calibre (rule of thumb: 70 ft per inch)."""

FT_TO_M = 0.3048


def safe_distance_m(calibre_inch: float, per_inch_ft: float = 70.0) -> float:
    """Minimum spectator distance in metres for a shell of the given calibre."""
    return round(calibre_inch * per_inch_ft * FT_TO_M, 1)


def main() -> None:
    for c in (2, 3, 4, 6, 8, 12):
        print(f'{c:2d}" shell -> {safe_distance_m(c):6.1f} m')


if __name__ == "__main__":
    main()
