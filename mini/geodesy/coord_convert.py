"""Convert between decimal degrees and degrees/minutes/seconds; parse DMS strings."""
import re


def to_dms(value: float, is_lat: bool = True) -> str:
    hemi = ("N" if value >= 0 else "S") if is_lat else ("E" if value >= 0 else "W")
    v = abs(value)
    d = int(v)
    m = int((v - d) * 60)
    s = (v - d - m / 60) * 3600
    return f"{d}°{m:02d}'{s:05.2f}\"{hemi}"


def from_dms(text: str) -> float:
    m = re.match(r"\s*(\d+)\D+(\d+)\D+([\d.]+)\D*([NSEW])", text)
    if not m:
        raise ValueError(f"bad DMS: {text!r}")
    d, mi, s, h = int(m[1]), int(m[2]), float(m[3]), m[4]
    val = d + mi / 60 + s / 3600
    return -val if h in "SW" else val


if __name__ == "__main__":
    s = to_dms(47.4979)
    print(s, to_dms(-0.1278, False))
    assert abs(from_dms(s) - 47.4979) < 1e-4
    print(from_dms("40°26'46.00\"N"))
