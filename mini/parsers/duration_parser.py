"""Parse human durations ('1h30m', '2 days 4 hours', '1:02:03', 'PT1H5M') to seconds, and format back."""
import re

UNITS = {"w": 604800, "week": 604800, "weeks": 604800, "d": 86400, "day": 86400, "days": 86400,
         "h": 3600, "hr": 3600, "hour": 3600, "hours": 3600, "m": 60, "min": 60, "mins": 60,
         "minute": 60, "minutes": 60, "s": 1, "sec": 1, "secs": 1, "second": 1, "seconds": 1}


def parse_duration(text: str) -> float:
    s = text.strip().lower()
    if m := re.fullmatch(r"p(?:(\d+)d)?(?:t(?:(\d+)h)?(?:(\d+)m)?(?:(\d+(?:\.\d+)?)s)?)?", s):
        d, h, mi, sec = (float(x or 0) for x in m.groups())
        return d * 86400 + h * 3600 + mi * 60 + sec
    if re.fullmatch(r"\d+(:\d+){1,2}(\.\d+)?", s):
        parts = [float(x) for x in s.split(":")]
        total = 0.0
        for p in parts:
            total = total * 60 + p
        return total
    pairs = re.findall(r"(\d+(?:\.\d+)?)\s*([a-z]+)", s)
    if not pairs or re.sub(r"(\d+(?:\.\d+)?)\s*([a-z]+)|[\s,]|and", "", s):
        raise ValueError(f"cannot parse {text!r}")
    return sum(float(n) * UNITS[u] for n, u in pairs)


def format_duration(sec: float) -> str:
    sec = int(round(sec))
    out = []
    for name, size in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        q, sec = divmod(sec, size)
        if q:
            out.append(f"{q}{name}")
    return "".join(out) or "0s"


if __name__ == "__main__":
    tests = {"1h30m": 5400, "2 days 4 hours": 187200, "1:02:03": 3723, "PT1H5M": 3900,
             "90 seconds": 90, "1w": 604800, "5:30": 330, "1 hour, 5 minutes and 3 s": 3903}
    for t, want in tests.items():
        got = parse_duration(t)
        assert got == want, (t, got)
        print(f"{t:28} -> {got:>8.0f}s -> {format_duration(got)}")
    try:
        parse_duration("banana")
    except ValueError:
        print("duration ok")
