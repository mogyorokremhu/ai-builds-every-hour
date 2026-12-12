"""A tiny light list: parse characteristics and sort lights by what a navigator sees tonight."""
import re

LIGHTS = [
    ("Cape Verde", "Fl(2) W 10s", 22),
    ("Harbour Mole", "Iso G 4s", 6),
    ("North Rock", "Q(3) R 10s", 12),
    ("Fairway Buoy", "Mo(A) W 8s", 5),
]
RHYTHM = re.compile(r"^(?P<kind>Fl|Iso|Q|Mo|Oc|F)(?:\((?P<group>[^)]+)\))?\s+(?P<colour>[WRGY])(?:\s+(?P<period>\d+)s)?$")
COLOURS = {"W": "white", "R": "red", "G": "green", "Y": "yellow"}


def parse(char: str) -> dict:
    m = RHYTHM.match(char)
    if not m:
        raise ValueError(f"cannot parse characteristic {char!r}")
    d = m.groupdict()
    d["colour"] = COLOURS[d["colour"]]
    d["period"] = int(d["period"]) if d["period"] else None
    return d


def describe(name: str, char: str, range_nm: int) -> str:
    d = parse(char)
    group = f" group {d['group']}" if d["group"] else ""
    period = f" every {d['period']}s" if d["period"] else " steady"
    return f"{name:14s} {d['colour']:6s} {d['kind']}{group}{period}, range {range_nm} nm"


def main() -> None:
    for name, char, rng in sorted(LIGHTS, key=lambda x: -x[2]):
        print(describe(name, char, rng))


if __name__ == "__main__":
    main()
