"""Parse and format durations like '1h30m', '90 min', '2d 3h' <-> seconds."""
import re

UNITS = {"d": 86400, "h": 3600, "m": 60, "min": 60, "s": 1, "sec": 1}


def parse(text: str) -> int:
    """Seconds from a duration string."""
    parts = re.findall(r"(\d+(?:\.\d+)?)\s*(d|h|min|sec|m|s)", text.lower())
    if not parts:
        raise ValueError(f"bad duration: {text!r}")
    return int(sum(float(n) * UNITS[u] for n, u in parts))


def fmt(secs: int) -> str:
    """Compact duration string, e.g. 5400 -> '1h30m'."""
    out = ""
    for u, n in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        q, secs = divmod(secs, n)
        if q:
            out += f"{q}{u}"
    return out or "0s"


if __name__ == "__main__":
    for s in ["1h30m", "90 min", "2d 3h", "45s", "1.5h"]:
        print(f"{s:8} -> {parse(s):7d}s -> {fmt(parse(s))}")
