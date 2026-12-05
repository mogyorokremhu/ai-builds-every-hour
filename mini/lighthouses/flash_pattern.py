"""Decode lighthouse light characteristics like 'Fl(2) W 10s' into an on/off timeline."""
import re

PATTERN = re.compile(r"^(Fl|Oc|Iso|Q|F)(?:\((\d+)\))?\s*([WRG]?)\s*(?:(\d+(?:\.\d+)?)s)?$")


def parse(spec: str):
    m = PATTERN.match(spec.strip())
    if not m:
        raise ValueError(f"bad characteristic: {spec!r}")
    kind, groups, colour, period = m.groups()
    return kind, int(groups or 1), colour or "W", float(period) if period else None


def timeline(spec: str, step: float = 0.5):
    """Return a string with '#' for lit and '.' for dark, one char per `step` seconds."""
    kind, n, _, period = parse(spec)
    if kind == "F":
        return "#" * 20
    if kind == "Q":
        period = 1.0
    steps = int(round(period / step))
    cells = ["."] * steps
    if kind == "Iso":
        cells[: steps // 2] = ["#"] * (steps // 2)
    elif kind == "Fl":  # short flashes of 1 step, 1 step gap
        for i in range(n):
            if 2 * i < steps:
                cells[2 * i] = "#"
    elif kind == "Oc":  # mostly lit, brief eclipses
        cells = ["#"] * steps
        for i in range(n):
            if 2 * i + 1 < steps:
                cells[2 * i + 1] = "."
    elif kind == "Q":
        cells[0] = "#"
    return "".join(cells)


if __name__ == "__main__":
    for s in ("Fl 5s", "Fl(2) W 10s", "Fl(3) R 20s", "Oc(2) 8s", "Iso 6s", "Q", "F"):
        print(f"{s:12s} {timeline(s) * 2}")
