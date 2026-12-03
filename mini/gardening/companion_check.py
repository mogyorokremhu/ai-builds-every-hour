"""Check a bed layout for good and bad companion plants."""
GOOD = {("tomato", "basil"), ("carrot", "onion"), ("cucumber", "dill"), ("lettuce", "radish")}
BAD = {("tomato", "fennel"), ("bean", "onion"), ("carrot", "dill"), ("potato", "tomato")}


def _has(pairs: set[tuple[str, str]], a: str, b: str) -> bool:
    return (a, b) in pairs or (b, a) in pairs


def check(bed: list[str]) -> dict[str, list[tuple[str, str]]]:
    """Compare every pair of neighbouring plants in a row."""
    res: dict[str, list[tuple[str, str]]] = {"good": [], "bad": []}
    for a, b in zip(bed, bed[1:]):
        if _has(GOOD, a, b):
            res["good"].append((a, b))
        elif _has(BAD, a, b):
            res["bad"].append((a, b))
    return res


def main() -> None:
    bed = ["tomato", "basil", "tomato", "fennel", "carrot", "onion", "bean"]
    r = check(bed)
    print("Bed:", " | ".join(bed))
    print("Good pairs:", r["good"])
    print("Bad pairs: ", r["bad"])


if __name__ == "__main__":
    main()
