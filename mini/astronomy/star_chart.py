"""Altitude/azimuth of a star from RA/Dec, observer latitude and local sidereal time."""
import math


def alt_az(ra_h: float, dec_deg: float, lat_deg: float, lst_h: float):
    ha = math.radians((lst_h - ra_h) * 15)
    dec, lat = math.radians(dec_deg), math.radians(lat_deg)
    sin_alt = math.sin(dec) * math.sin(lat) + math.cos(dec) * math.cos(lat) * math.cos(ha)
    alt = math.asin(sin_alt)
    az = math.atan2(-math.sin(ha) * math.cos(dec),
                    math.sin(dec) * math.cos(lat) - math.cos(dec) * math.sin(lat) * math.cos(ha))
    return math.degrees(alt), math.degrees(az) % 360


STARS = {"Polaris": (2.53, 89.26), "Sirius": (6.75, -16.72), "Vega": (18.62, 38.78),
         "Betelgeuse": (5.92, 7.41), "Arcturus": (14.26, 19.18)}

if __name__ == "__main__":
    lat, lst = 47.5, 6.0  # Budapest-ish
    for n, (ra, dec) in STARS.items():
        alt, az = alt_az(ra, dec, lat, lst)
        print(f"{n:11s} alt {alt:6.1f}  az {az:6.1f}  {'up' if alt > 0 else 'below horizon'}")
