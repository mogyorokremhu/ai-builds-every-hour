"""French revolutionary decimal time: 10 h/day, 100 min/h, 100 s/min."""


def to_decimal(h: int, m: int, s: int = 0) -> tuple[int, int, int]:
    frac = (h * 3600 + m * 60 + s) / 86400
    total = int(frac * 100000)
    return total // 10000, total // 100 % 100, total % 100


def to_standard(dh: int, dm: int, ds: int = 0) -> tuple[int, int, int]:
    secs = round((dh * 10000 + dm * 100 + ds) * 86400 / 100000)
    return secs // 3600, secs // 60 % 60, secs % 60


if __name__ == "__main__":
    for t in ((0, 0, 0), (6, 0, 0), (12, 0, 0), (18, 30, 0)):
        d = to_decimal(*t)
        print("%02d:%02d:%02d -> %d:%02d:%02d decimal" % (*t, *d))
    print("decimal 5:00:00 ->", to_standard(5, 0, 0))
