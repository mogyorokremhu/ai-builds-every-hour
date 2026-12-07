"""Wind gradient: power-law wind profile v(h) = v_ref * (h / h_ref) ** alpha."""


def wind_at(h: float, v_ref: float = 5.0, h_ref: float = 10.0, alpha: float = 0.14) -> float:
    """Wind speed at height h metres."""
    return v_ref * (h / h_ref) ** alpha


if __name__ == "__main__":
    for h in (5, 10, 25, 50, 100, 150):
        v = wind_at(h)
        print(f"{h:4d} m: {v:5.2f} m/s " + "#" * int(v * 5))
