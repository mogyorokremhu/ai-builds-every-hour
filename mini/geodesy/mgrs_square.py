"""100 km grid-square letters (MGRS style) from UTM zone, easting and northing."""

COL_SETS = ["ABCDEFGH", "JKLMNPQR", "STUVWXYZ"]
ROW_LETTERS = "ABCDEFGHJKLMNPQRSTUV"


def square_id(zone: int, easting: float, northing: float) -> str:
    """Two-letter 100 km square for a UTM coordinate (WGS-84 lettering)."""
    col = COL_SETS[(zone - 1) % 3][int(easting // 100_000) - 1]
    offset = 5 if zone % 2 == 0 else 0
    row = ROW_LETTERS[(int(northing // 100_000) + offset) % 20]
    return col + row


def short_ref(zone: int, easting: float, northing: float, digits: int = 5) -> str:
    """Truncated numeric reference inside the square, e.g. 12345 67890."""
    e, n = int(easting % 100_000), int(northing % 100_000)
    step = 10 ** (5 - digits)
    return f"{e // step:0{digits}d} {n // step:0{digits}d}"


if __name__ == "__main__":
    # Budapest area: zone 34, ~ E 355000 N 5262000
    sq = square_id(34, 355_000, 5_262_000)
    print("zone 34 square:", sq, short_ref(34, 355_000, 5_262_000, 4))
    assert square_id(31, 166_000, 0) == "AA"
    assert len(sq) == 2
    assert short_ref(34, 355_123, 5_262_987, 3) == "551 629"
    print("self-checks passed")
