"""Caffeine remaining in the body, using a ~5 hour half-life."""
HALF_LIFE_H = 5.0
MG_PER_CUP = {"green": 30, "white": 25, "oolong": 40, "black": 50, "puerh": 60, "herbal": 0}


def remaining(mg: float, hours: float) -> float:
    return mg * 0.5 ** (hours / HALF_LIFE_H)


def main() -> None:
    drinks = [("black", 8.0), ("green", 11.0), ("oolong", 15.0)]  # (tea, clock hour)
    print("hour  caffeine (mg)")
    for hour in range(8, 24, 2):
        total = sum(remaining(MG_PER_CUP[t], hour - h) for t, h in drinks if hour >= h)
        print(f"{hour:4}  {total:6.1f} " + "#" * int(total / 2))


if __name__ == "__main__":
    main()
