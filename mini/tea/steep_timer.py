"""Recommended steeping temperature and time for common tea types."""
import sys

TEAS = {
    "green": (80, 120, 3),
    "white": (85, 150, 3),
    "oolong": (95, 180, 5),
    "black": (95, 210, 4),
    "puerh": (100, 30, 8),
    "herbal": (100, 300, 2),
}


def steep_time(tea: str, infusion: int = 1) -> int:
    """Seconds for the given infusion number; each re-steep adds 25%."""
    _, secs, _ = TEAS[tea]
    return round(secs * (1 + 0.25 * (infusion - 1)))


def main() -> None:
    for tea, (temp, secs, max_inf) in TEAS.items():
        times = ", ".join(f"{steep_time(tea, i)}s" for i in range(1, max_inf + 1))
        print(f"{tea:7} {temp:3}C  infusions: {times}")
    if len(sys.argv) > 1 and sys.argv[1] in TEAS:
        print("picked:", sys.argv[1], steep_time(sys.argv[1]), "s")


if __name__ == "__main__":
    main()
