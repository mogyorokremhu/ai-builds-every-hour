"""Plan warp ends with a doubled selvedge and a repeat-aligned body."""
import argparse


def plan(width_in: float, epi: float, repeat: int, selvedge_doubled: int = 4) -> dict:
    """Total ends = body (multiple of repeat) + doubled selvedge on each side."""
    raw = round(width_in * epi)
    body = max(repeat, round((raw - 2 * selvedge_doubled) / repeat) * repeat)
    total = body + 2 * selvedge_doubled
    return {"raw": raw, "body": body, "selvedge_each_side": selvedge_doubled,
            "total": total, "actual_width_in": round(total / epi, 2)}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--width", type=float, default=20)
    p.add_argument("--epi", type=float, default=12)
    p.add_argument("--repeat", type=int, default=8)
    a = p.parse_args()
    for k, v in plan(a.width, a.epi, a.repeat).items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
