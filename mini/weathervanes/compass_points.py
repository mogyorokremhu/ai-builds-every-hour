"""Turn a vane bearing (degrees, direction the wind comes FROM) into a 16-point compass name."""
NAMES = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]

def compass_point(bearing_deg: float) -> str:
    return NAMES[int(((bearing_deg % 360) + 11.25) // 22.5) % 16]

def vane_reading(wind_to_deg: float) -> str:
    """A vane points into the wind, so the wind blows toward wind_to_deg and comes from the opposite side."""
    return compass_point(wind_to_deg + 180)

if __name__ == "__main__":
    for b in (0, 45, 100, 200, 359):
        print(f"wind toward {b:3d} deg -> {vane_reading(b)} wind")
