"""Latitude from a meridian (noon) sight of the Sun."""


def latitude_from_noon(ho_deg: float, declination_deg: float, sun_bearing_south: bool = True) -> float:
    """Latitude in degrees (north positive). Sun due south of observer when sun_bearing_south."""
    zenith = 90 - ho_deg
    return declination_deg + zenith if sun_bearing_south else declination_deg - zenith


if __name__ == "__main__":
    # Ho 52 deg, declination +10 deg N, sun to the south.
    print(f"latitude: {latitude_from_noon(52, 10):.1f} N")
    # Sun to the north of an observer in the southern hemisphere.
    print(f"latitude: {latitude_from_noon(60, -5, sun_bearing_south=False):.1f}")
