"""Data-size converter: decimal (kB) and binary (KiB) units."""

UNITS = {"B": 1, "kB": 10**3, "MB": 10**6, "GB": 10**9, "TB": 10**12,
         "KiB": 2**10, "MiB": 2**20, "GiB": 2**30, "TiB": 2**40}


def convert(value: float, src: str, dst: str) -> float:
    return value * UNITS[src] / UNITS[dst]


def human(n: int, binary: bool = True) -> str:
    base, names = (1024, ["B", "KiB", "MiB", "GiB", "TiB"]) if binary else (1000, ["B", "kB", "MB", "GB", "TB"])
    x = float(n)
    for name in names:
        if x < base or name == names[-1]:
            return f"{x:.1f} {name}"
        x /= base


if __name__ == "__main__":
    print(f"1 TB = {convert(1, 'TB', 'TiB'):.4f} TiB")
    print(human(5_000_000_000), "|", human(5_000_000_000, False))
