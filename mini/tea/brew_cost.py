"""Cost per cup of tea from leaf price, dose and cup size."""
PRICES_PER_100G = {"supermarket black": 4.0, "sencha": 12.0, "oolong": 20.0, "pu-erh": 25.0, "matcha": 35.0}
DOSE_G_PER_CUP = {"supermarket black": 2.0, "sencha": 3.0, "oolong": 5.0, "pu-erh": 5.0, "matcha": 2.0}


def cost_per_cup(tea: str, cups: int = 1) -> float:
    return round(PRICES_PER_100G[tea] / 100 * DOSE_G_PER_CUP[tea] * cups, 3)


def main() -> None:
    for tea in PRICES_PER_100G:
        print(f"{tea:18} {cost_per_cup(tea):6.3f} per cup  {cost_per_cup(tea, 30):7.2f} per 30 cups")


if __name__ == "__main__":
    main()
