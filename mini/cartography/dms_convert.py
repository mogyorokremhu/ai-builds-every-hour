"""Convert coordinates between decimal degrees and degrees/minutes/seconds."""
import sys

def to_dms(value: float, is_lat: bool = True) -> str:
    hemi = ("N" if value >= 0 else "S") if is_lat else ("E" if value >= 0 else "W")
    v = abs(value)
    d = int(v)
    m = int((v - d) * 60)
    s = round((v - d - m / 60) * 3600, 2)
    if s >= 60:
        s = 0.0
        m += 1
    if m >= 60:
        m = 0
        d += 1
    return f"{d}°{m:02d}'{s:05.2f}\"{hemi}"

def from_dms(d: float, m: float, s: float, hemi: str) -> float:
    v = d + m / 60 + s / 3600
    return -v if hemi.upper() in ("S", "W") else v

if __name__ == "__main__":
    lat = float(sys.argv[1]) if len(sys.argv) > 1 else 46.6833
    lon = float(sys.argv[2]) if len(sys.argv) > 2 else 21.0833
    print(to_dms(lat), to_dms(lon, False))
    print(round(from_dms(46, 41, 0, "N"), 4))
