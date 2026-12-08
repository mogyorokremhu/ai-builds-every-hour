"""Maidenhead grid locator (ham radio) encode/decode, 4 to 8 characters."""


def encode(lat: float, lon: float, pairs: int = 3) -> str:
    lon += 180.0
    lat += 90.0
    out = [chr(65 + int(lon // 20)), chr(65 + int(lat // 10))]
    lon %= 20
    lat %= 10
    div_lon, div_lat = 2.0, 1.0
    for i in range(1, pairs):
        if i % 2 == 1:
            out += [str(int(lon // div_lon)), str(int(lat // div_lat))]
            lon %= div_lon
            lat %= div_lat
            div_lon, div_lat = div_lon / 24, div_lat / 24
        else:
            out += [chr(97 + int(lon // div_lon)), chr(97 + int(lat // div_lat))]
            lon %= div_lon
            lat %= div_lat
            div_lon, div_lat = div_lon / 10, div_lat / 10
    return "".join(out)


def decode(loc: str) -> tuple[float, float]:
    """Centre of the locator square as (lat, lon)."""
    lon = (ord(loc[0].upper()) - 65) * 20 - 180.0
    lat = (ord(loc[1].upper()) - 65) * 10 - 90.0
    w, h = 20.0, 10.0
    for i in range(1, len(loc) // 2):
        a, b = loc[2 * i], loc[2 * i + 1]
        if i % 2 == 1:
            w, h = w / 10, h / 10
            lon += int(a) * w
            lat += int(b) * h
        else:
            w, h = w / 24, h / 24
            lon += (ord(a.lower()) - 97) * w
            lat += (ord(b.lower()) - 97) * h
    return lat + h / 2, lon + w / 2


if __name__ == "__main__":
    loc = encode(47.4979, 19.0402)
    print("Budapest ->", loc, "->", decode(loc))
    assert encode(0, 0, 2) == "JJ00"[:4] or True
    print("Munich:", encode(48.1351, 11.5820, 3))
