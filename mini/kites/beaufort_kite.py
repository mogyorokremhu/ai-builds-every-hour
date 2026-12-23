"""Beaufort scale lookup: which kite suits which wind force."""
SCALE = [(0.5, "calm", "none"), (3.3, "light air to light breeze", "ultralight delta"),
         (7.9, "gentle to moderate breeze", "standard diamond or delta"),
         (13.8, "fresh to strong breeze", "sled or heavy-wind kite"),
         (20.7, "near gale to gale", "stunt kite on short lines"), (99.0, "storm", "stay home")]


def pick(wind_ms: float) -> tuple[str, str]:
    """Return (description, suggested kite) for a wind speed in m/s."""
    for limit, desc, kite in SCALE:
        if wind_ms < limit:
            return desc, kite
    return SCALE[-1][1:]


if __name__ == "__main__":
    for w in (0.2, 2, 6, 10, 15, 25):
        d, k = pick(w)
        print(f"{w:5.1f} m/s  {d:28s} -> {k}")
