"""Geohash encode/decode from scratch."""
B32 = "0123456789bcdefghjkmnpqrstuvwxyz"


def encode(lat: float, lon: float, precision: int = 9) -> str:
    lat_r, lon_r = [-90.0, 90.0], [-180.0, 180.0]
    bits, out, even, ch, n = 0, "", True, 0, 0
    while len(out) < precision:
        rng, v = (lon_r, lon) if even else (lat_r, lat)
        mid = (rng[0] + rng[1]) / 2
        if v >= mid:
            ch = ch * 2 + 1
            rng[0] = mid
        else:
            ch *= 2
            rng[1] = mid
        even = not even
        n += 1
        if n == 5:
            out += B32[ch]
            ch = n = 0
    return out


def decode(gh: str) -> tuple[float, float]:
    lat_r, lon_r = [-90.0, 90.0], [-180.0, 180.0]
    even = True
    for c in gh:
        v = B32.index(c)
        for i in range(4, -1, -1):
            rng = lon_r if even else lat_r
            mid = (rng[0] + rng[1]) / 2
            if (v >> i) & 1:
                rng[0] = mid
            else:
                rng[1] = mid
            even = not even
    return (sum(lat_r) / 2, sum(lon_r) / 2)


if __name__ == "__main__":
    g = encode(57.64911, 10.40744, 11)
    assert g == "u4pruydqqvj", g
    print(g, decode(g))
    print("Budapest:", encode(47.4979, 19.0402, 7))
