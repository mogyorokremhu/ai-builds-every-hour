"""Bitter end: how much rode remains when the anchor is set, and whether the end is safely made fast."""


def remaining_rode(total_m: float, paid_out_m: float) -> float:
    """Rode left aboard after paying out `paid_out_m`."""
    return max(total_m - paid_out_m, 0.0)


def bitter_end_safe(total_m: float, paid_out_m: float, reserve_m: float = 3.0) -> bool:
    """True if at least `reserve_m` stays aboard so the bitter end never runs out of the locker."""
    return remaining_rode(total_m, paid_out_m) >= reserve_m


def main() -> None:
    for out in (30, 45, 58):
        print(f"{out} m out of 60 m: {remaining_rode(60, out):4.1f} m left, safe={bitter_end_safe(60, out)}")


if __name__ == "__main__":
    main()
