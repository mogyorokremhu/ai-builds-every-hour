"""Time unit conversions and human-readable durations."""
SECONDS = {"ns": 1e-9, "us": 1e-6, "ms": 1e-3, "s": 1, "min": 60, "h": 3600,
           "day": 86400, "week": 604800, "year": 31556952}


def convert(value: float, src: str, dst: str) -> float:
    return value * SECONDS[src] / SECONDS[dst]


def humanize(seconds: float) -> str:
    """Format seconds as e.g. '1d 2h 3m 4s'."""
    seconds = int(round(seconds))
    parts = []
    for name, size in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        n, seconds = divmod(seconds, size)
        if n or (name == "s" and not parts):
            parts.append(f"{n}{name}")
    return " ".join(parts)


if __name__ == "__main__":
    print(convert(1.5, "h", "min"), humanize(93784))
