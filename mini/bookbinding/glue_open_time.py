"""Working time of PVA vs wheat paste vs hide glue, adjusted for room temperature."""
BASE_MIN = {"pva": 8.0, "wheat paste": 20.0, "hide glue": 3.0}  # minutes at 20 C


def open_time(glue: str, temp_c: float = 20.0) -> float:
    """Roughly halves per +10 C above 20 C, doubles per 10 C below."""
    if glue not in BASE_MIN:
        raise KeyError(f"unknown glue {glue!r}")
    return BASE_MIN[glue] * 2 ** ((20.0 - temp_c) / 10.0)


if __name__ == "__main__":
    for g in BASE_MIN:
        print(f"{g:12s} 15C {open_time(g, 15):5.1f} min   30C {open_time(g, 30):5.1f} min")
    assert abs(open_time("pva", 30) - 4.0) < 1e-9
